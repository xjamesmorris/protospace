#!/usr/bin/env python3
"""Report which Sonata One parts a STEP or STL model contains.

Usage:
    check-models.py [--require key|all] [--verbose] FILE.step|FILE.stl ...

Each part is looked up by position, not by name, so this also works on files
whose reference designators were lost in another CAD program. A part counts as
present when the model has a part (STEP) or mesh (STL) filling the bounding
box that parts.tsv records for it, within --tol millimetres.

STEP files are read through step-bboxes.sh (needs OCCT's DRAWEXE). STL files
are read directly (binary STL only; needs numpy).

Exit status is 0 unless --require is given and a required part is missing.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import csv
import re
import struct
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOX = ("xmin", "ymin", "zmin", "xmax", "ymax", "zmax")


def natural(ref: str):
    return (re.sub(r"\d+", "", ref), int(re.sub(r"\D", "", ref) or 0))


def load_parts(path: Path) -> dict[str, dict]:
    with open(path, newline="") as f:
        return {
            r["ref"]: {"key": r["key"] == "key", "box": [float(r[k]) for k in BOX]}
            for r in csv.DictReader(f, delimiter="\t")
        }


def step_present(path: Path, parts: dict[str, dict], tol: float):
    """Return (refs present, [(name, nearest ref, distance)] for unmatched rows)."""
    res = subprocess.run([str(HERE / "step-bboxes.sh"), str(path)],
                         capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "step-bboxes.sh failed")
    present, unmatched = set(), []
    for row in csv.DictReader(res.stdout.splitlines(), delimiter="\t"):
        box = [float(row[k]) for k in BOX]
        ref, dist = min(
            ((r, max(abs(a - b) for a, b in zip(p["box"], box))) for r, p in parts.items()),
            key=lambda t: t[1],
        )
        if dist <= tol:
            present.add(ref)
        else:
            unmatched.append((row["name"], ref, dist))
    return present, unmatched


def stl_present(path: Path, parts: dict[str, dict], tol: float):
    """A part is present when mesh vertices inside its box reach all six faces."""
    try:
        import numpy as np
    except ImportError:
        raise RuntimeError("checking an STL needs numpy") from None
    data = path.read_bytes()
    if len(data) < 84:
        raise RuntimeError("not a binary STL")
    count, = struct.unpack_from("<I", data, 80)
    if len(data) != 84 + 50 * count:
        raise RuntimeError("not a binary STL (ASCII STL is not supported)")
    tri = np.frombuffer(data, count=count, offset=84, dtype=np.dtype(
        [("normal", "<f4", 3), ("v", "<f4", (3, 3)), ("attr", "<u2")]))
    v = np.unique(tri["v"].reshape(-1, 3).astype(np.float64), axis=0)   # sorted by x
    xs = v[:, 0]
    present = set()
    for ref, p in parts.items():
        b = p["box"]
        cand = v[np.searchsorted(xs, b[0] - tol):np.searchsorted(xs, b[3] + tol, side="right")]
        inside = cand[
            (cand[:, 1] >= b[1] - tol) & (cand[:, 1] <= b[4] + tol)
            & (cand[:, 2] >= b[2] - tol) & (cand[:, 2] <= b[5] + tol)
        ]
        if len(inside) >= 4:
            lo, hi = inside.min(0), inside.max(0)
            if all(lo[i] <= b[i] + tol and hi[i] >= b[i + 3] - tol for i in range(3)):
                present.add(ref)
    return present, []


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="+", type=Path, metavar="FILE")
    ap.add_argument("--parts", type=Path, default=HERE.parent / "parts.tsv",
                    help="reference table (default: ../parts.tsv)")
    ap.add_argument("--tol", type=float, default=0.1, help="tolerance in mm (default 0.1)")
    ap.add_argument("--require", choices=("key", "all"),
                    help="fail if a key part, or any part, is missing")
    ap.add_argument("--verbose", action="store_true", help="list every part found")
    args = ap.parse_args(argv)

    parts = load_parts(args.parts)
    key = {r for r, p in parts.items() if p["key"]}
    other = set(parts) - key - {"PCB"}
    status = 0
    for path in args.files:
        try:
            if path.suffix.lower() in (".step", ".stp"):
                present, unmatched = step_present(path, parts, args.tol)
            elif path.suffix.lower() == ".stl":
                present, unmatched = stl_present(path, parts, args.tol)
            else:
                raise RuntimeError("expected a .step, .stp or .stl file")
        except (OSError, RuntimeError) as e:
            print(f"{path}: {e}", file=sys.stderr)
            status = 1
            continue

        missing_key = sorted(key - present, key=natural)
        missing_other = sorted(other - present, key=natural)
        print(f"{path.name}:")
        print(f"  board      {'present' if 'PCB' in present else 'MISSING'}")
        print(f"  key parts  {len(key & present)} of {len(key)}"
              + (f"   missing: {' '.join(missing_key)}" if missing_key else ""))
        line = f"  other      {len(other & present)} of {len(other)}"
        if 0 < len(missing_other) <= 12:
            line += f"   missing: {' '.join(missing_other)}"
        print(line)
        for name, ref, dist in unmatched:
            print(f"  not in the table: {name!r} (nearest {ref}, {dist:.2f} mm off)")
        if args.verbose:
            print("  found: " + " ".join(sorted(present - {"PCB"}, key=natural)))

        if args.require and ("PCB" not in present or missing_key
                             or (args.require == "all" and missing_other)):
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
