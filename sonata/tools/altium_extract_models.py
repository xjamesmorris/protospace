#!/usr/bin/env python3
"""Extract the 3D models embedded in an Altium .PcbDoc.

KiCad's Altium importer writes a board's embedded STEP models to
``ALTIUM_EMBEDDED_MODELS/`` beside the project and points footprints at
``${KIPRJMOD}/ALTIUM_EMBEDDED_MODELS/<name>``. Projects ported that way often
commit the .kicad_pcb but not that directory, so 3D export finds no models.
This script regenerates the directory from the original .PcbDoc using the
same naming rule as KiCad, with no KiCad or third-party Python needed.

Usage:
    altium_extract_models.py BOARD.PcbDoc OUTDIR [--check BOARD.kicad_pcb]

``--check`` lists every ALTIUM_EMBEDDED_MODELS reference in the KiCad board
and reports any that the extraction did not produce.

Format notes: a PcbDoc is an OLE compound file. Storage ``Models`` holds a
``Data`` stream of records (uint32 LE length, then ``|KEY=VALUE|...`` text,
NUL-terminated) and one stream per record, ``Models/<index>``, each a
zlib-compressed STEP file.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import re
import struct
import sys
import zlib
from pathlib import Path

ENDOFCHAIN = 0xFFFFFFFE
NOSTREAM = 0xFFFFFFFF
# KiCad falls back to model_<index> for names its host OS cannot use as a
# file name; use the strictest (Windows) set so the result matches either way.
FORBIDDEN = set('\\/:"<>|*?')


class CompoundFile:
    """Minimal read-only OLE compound file (CFB) reader."""

    def __init__(self, path: Path) -> None:
        d = self.d = path.read_bytes()
        if d[:8] != bytes.fromhex("D0CF11E0A1B11AE1"):
            raise ValueError(f"{path}: not an OLE compound file")
        self.ss = 1 << struct.unpack_from("<H", d, 0x1E)[0]
        self.mss = 1 << struct.unpack_from("<H", d, 0x20)[0]
        first_dir, = struct.unpack_from("<I", d, 0x30)
        self.cutoff, first_mfat, n_mfat, first_difat, n_difat = struct.unpack_from("<IIIII", d, 0x38)
        per_sector = self.ss // 4
        difat = list(struct.unpack_from("<109I", d, 0x4C))
        sec = first_difat
        for _ in range(n_difat):
            entries = struct.unpack_from(f"<{per_sector}I", d, self._off(sec))
            difat += entries[:-1]
            sec = entries[-1]
        self.fat: list[int] = []
        for sec in difat:
            if sec < 0xFFFFFFFA:
                self.fat += struct.unpack_from(f"<{per_sector}I", d, self._off(sec))
        self.minifat: list[int] = []
        if n_mfat:
            raw = self._chain(first_mfat)
            self.minifat = list(struct.unpack(f"<{len(raw) // 4}I", raw))
        dirs = self._chain(first_dir)
        self.entries = []
        for i in range(len(dirs) // 128):
            e = dirs[i * 128:(i + 1) * 128]
            nlen, = struct.unpack_from("<H", e, 64)
            left, right, child = struct.unpack_from("<III", e, 68)
            start, size = struct.unpack_from("<IQ", e, 116)
            self.entries.append({"name": e[:max(nlen - 2, 0)].decode("utf-16-le"),
                                 "left": left, "right": right, "child": child,
                                 "start": start, "size": size})
        root = self.entries[0]
        self.ministream = self._chain(root["start"])[:root["size"]]

    def _off(self, sec: int) -> int:
        return (sec + 1) * self.ss

    def _chain(self, start: int) -> bytes:
        out, sec, hops = bytearray(), start, 0
        while sec != ENDOFCHAIN:
            if sec >= len(self.fat) or hops > len(self.fat):
                raise ValueError("corrupt FAT chain")
            out += self.d[self._off(sec):self._off(sec) + self.ss]
            sec, hops = self.fat[sec], hops + 1
        return bytes(out)

    def _children(self, idx: int) -> dict[str, int]:
        out, stack = {}, [self.entries[idx]["child"]]
        while stack:
            i = stack.pop()
            if i == NOSTREAM or i >= len(self.entries) or i in out.values():
                continue
            e = self.entries[i]
            out[e["name"]] = i
            stack += [e["left"], e["right"]]
        return out

    def read(self, path: str) -> bytes:
        idx = 0
        for part in path.split("/"):
            kids = self._children(idx)
            if part not in kids:
                raise KeyError(path)
            idx = kids[part]
        e = self.entries[idx]
        if e["size"] >= self.cutoff:
            return self._chain(e["start"])[:e["size"]]
        out, sec = bytearray(), e["start"]
        while sec != ENDOFCHAIN and len(out) < e["size"]:
            out += self.ministream[sec * self.mss:(sec + 1) * self.mss]
            sec = self.minifat[sec]
        return bytes(out[:e["size"]])


def model_records(data: bytes):
    """Yield the property dict of each record in Models/Data, in order."""
    pos = 0
    while len(data) - pos >= 4:
        length, = struct.unpack_from("<I", data, pos)
        text = data[pos + 4:pos + 4 + length].rstrip(b"\0").decode("cp1252")
        pos += 4 + length
        props = {}
        for field in text.split("|"):
            key, sep, value = field.partition("=")
            if sep:
                props[key.strip().upper()] = value
        yield props


def storage_name(name: str, idx: int) -> str:
    valid = bool(name) and name.isascii() and not (FORBIDDEN & set(name))
    return name if valid else f"model_{idx}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("pcbdoc", type=Path)
    ap.add_argument("outdir", type=Path)
    ap.add_argument("--check", type=Path, metavar="KICAD_PCB")
    args = ap.parse_args(argv)

    cf = CompoundFile(args.pcbdoc)
    args.outdir.mkdir(parents=True, exist_ok=True)
    written, failed = set(), []
    for idx, props in enumerate(model_records(cf.read("Models/Data"))):
        name = storage_name(props.get("NAME", ""), idx)
        try:
            step = zlib.decompress(cf.read(f"Models/{idx}"), 47)   # zlib or gzip
        except (KeyError, zlib.error) as e:
            failed.append(f"{idx} {name}: {e}")
            continue
        (args.outdir / name).write_bytes(step)
        written.add(name)
    print(f"extracted {len(written)} models to {args.outdir}")
    for f in failed:
        print(f"  failed: {f}", file=sys.stderr)

    if args.check:
        refs = set(re.findall(r'ALTIUM_EMBEDDED_MODELS/([^"\n]+)"', args.check.read_text(errors="replace")))
        missing = sorted(refs - written)
        print(f"{args.check.name}: {len(refs)} distinct model references, {len(missing)} unresolved")
        for m in missing:
            print(f"  missing: {m}")
        return 1 if missing or failed else 0
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
