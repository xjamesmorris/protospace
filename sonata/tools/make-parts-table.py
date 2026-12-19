#!/usr/bin/env python3
"""Build parts.tsv: every modelled part of the Sonata One board with its
reference designator, 3D model name, side and bounding box.

Usage:
    step-bboxes.sh FULL.step > bboxes.tsv
    make-parts-table.py SONATA-ONE.kicad_pcb bboxes.tsv > parts.tsv

FULL.step must be a KiCad export of the fully populated board, where part
names are reference designators (export-models.sh writes one). The board file
supplies the model name of each part. Boxes are in the model's own frame, in
mm: x = KiCad x, y = -KiCad y, z = 0 at the board's bottom face.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

# The parts that shape an enclosure: connectors, headers, switches, display.
KEY_PARTS = set(
    "E1 E2 E3 J1 J2 J3 J4 J5 J6 J7 LCD1 P1 P2 P3 P4 P5 P6 P7 P11 P12 "
    "PMOD0 PMOD1 SD1 SW1 SW2 SW3 SW4 SW5 SW6 SW7 SW8".split()
)
BOARD_PRODUCT = "SONATA-ONE_PCB"
BOX = ("xmin", "ymin", "zmin", "xmax", "ymax", "zmax")


def natural(ref: str):
    return (re.sub(r"\d+", "", ref), int(re.sub(r"\D", "", ref) or 0))


def board_models(path: Path) -> dict[str, str]:
    """Reference designator -> file name of its 3D model, for parts that have one."""
    text = path.read_text(errors="replace")
    models = {}
    for block in re.split(r'\n\t\(footprint "', text)[1:]:
        ref = re.search(r'\(property "Reference" "([^"]*)"', block)
        model = re.search(r'\(model "([^"]+)"', block)
        if ref and model:
            models[ref.group(1)] = model.group(1).rsplit("/", 1)[-1]
    return models


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    models = board_models(Path(argv[1]))
    with open(argv[2], newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    board = [r for r in rows if r["product"] == BOARD_PRODUCT]
    if len(board) != 1:
        print(f"expected one {BOARD_PRODUCT} row, found {len(board)}", file=sys.stderr)
        return 1
    z_bottom, z_top = float(board[0]["zmin"]), float(board[0]["zmax"])

    parts = {r["name"]: r for r in rows if r["product"] != BOARD_PRODUCT}
    unknown = sorted(set(parts) - set(models), key=natural)
    absent = sorted(set(models) - set(parts), key=natural)
    if unknown or absent:
        print(f"parts not in the board file: {unknown}", file=sys.stderr)
        print(f"board parts with a model but not in the STEP: {absent}", file=sys.stderr)
        return 1

    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(("ref", "key", "side", "model", *BOX))
    out.writerow(("PCB", "-", "-", BOARD_PRODUCT, *(f"{float(board[0][k]):.3f}" for k in BOX)))
    for ref in sorted(parts, key=natural):
        r = parts[ref]
        above = float(r["zmax"]) - z_top
        below = z_bottom - float(r["zmin"])
        out.writerow((
            ref,
            "key" if ref in KEY_PARTS else "-",
            "top" if above >= below else "bottom",
            models[ref],
            *(f"{float(r[k]):.3f}" for k in BOX),
        ))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
