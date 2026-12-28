#!/usr/bin/env python3
"""Render a PNG preview of an STL model.

Usage:
    render-stl.py [--az DEG] [--el DEG] [--size WxH] [-o OUT.png] FILE.stl ...

Writes FILE.png beside each FILE.stl, or OUT.png when -o is given with a
single input. The view is orthographic with z up. --az turns the camera around
the model: 0 looks at the side facing -y, positive values move the camera
towards +x. --el raises it above the horizon.

Colours come from the file when it has them: binary STL files that carry
per-triangle colours in the attribute word are drawn in those colours, in
either of the two common conventions (the one with "COLOR=" in the header, and
the one that marks a valid colour with bit 15). Everything else is drawn grey.

The picture is drawn by a small software rasteriser, so this needs no display
and no 3D library: only numpy and Pillow.

Copyright (C) 2026 James Morris
SPDX-License-Identifier: GPL-3.0-only
"""
from __future__ import annotations

import argparse
import re
import struct
import sys
from pathlib import Path

import numpy as np
from PIL import Image

GREY = (160, 160, 160)
BACKGROUND = (255, 255, 255)
SUPERSAMPLE = 3            # the picture is drawn this many times larger, then reduced
MARGIN = 0.06              # blank border, as a fraction of the shorter side
CREASE_DEG = 28.0          # draw a line where neighbouring faces differ by more than this
ROW_BATCH = 2_000_000      # scanline rows handled at once
PIXEL_BATCH = 6_000_000    # covered pixels handled at once


def load_stl(path: Path):
    """Return (vertices [n, 3, 3] float64, colours [n, 3] uint8)."""
    data = path.read_bytes()
    count = struct.unpack_from("<I", data, 80)[0] if len(data) >= 84 else -1
    if len(data) == 84 + 50 * count:
        rec = np.frombuffer(
            data, offset=84, count=count,
            dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
        attr = rec["a"].astype(np.int64)
        field = [(attr >> s & 31) * 255 // 31 for s in (0, 5, 10)]
        m = re.search(rb"COLOR=(.{3})", data[:80], re.S)
        if m:       # low five bits are red; bit 15 set means "use the header colour"
            rgb = np.stack(field, axis=1)
            rgb[attr >> 15 == 1] = list(m.group(1))
        else:       # low five bits are blue; bit 15 clear means "no colour"
            rgb = np.stack(field[::-1], axis=1)
            rgb[attr >> 15 == 0] = GREY
        return rec["v"].astype(np.float64), rgb.astype(np.uint8)
    nums = re.findall(rb"vertex\s+(\S+)\s+(\S+)\s+(\S+)", data)
    if not nums or len(nums) % 3:
        raise ValueError("neither a binary STL nor an ASCII STL")
    verts = np.array(nums, dtype=np.float64).reshape(-1, 3, 3)
    return verts, np.tile(np.uint8(GREY), (len(verts), 1))


def camera(az_deg: float, el_deg: float) -> np.ndarray:
    """Rows are the right, up and towards-the-camera directions."""
    az, el = np.radians(az_deg), np.radians(el_deg)
    return np.array([
        [np.cos(az), np.sin(az), 0.0],
        [-np.sin(el) * np.sin(az), np.sin(el) * np.cos(az), np.cos(el)],
        [np.sin(az) * np.cos(el), -np.cos(az) * np.cos(el), np.sin(el)],
    ])


def rasterise(px, py, depth, width: int, height: int):
    """Scan-convert triangles. Return (depth buffer, triangle index buffer).

    px, py and depth are [n, 3]. Larger depth is nearer. A pixel belongs to a
    triangle when its centre is inside it; the nearest triangle wins.
    """
    n = len(px)
    zbuf = np.full(width * height, -np.inf, dtype=np.float32)
    ibuf = np.full(width * height, -1, dtype=np.int32)

    # Depth as a plane over the image: depth = d0 + gx * (x - x0) + gy * (y - y0).
    ax, ay, ad = px[:, 1] - px[:, 0], py[:, 1] - py[:, 0], depth[:, 1] - depth[:, 0]
    bx, by, bd = px[:, 2] - px[:, 0], py[:, 2] - py[:, 0], depth[:, 2] - depth[:, 0]
    det = ax * by - ay * bx
    flat = np.abs(det) < 1e-12
    det = np.where(flat, 1.0, det)
    gx = np.where(flat, 0.0, (ad * by - ay * bd) / det)
    gy = np.where(flat, 0.0, (ax * bd - ad * bx) / det)
    dmin, dmax = depth.min(axis=1), depth.max(axis=1)

    # Vertices sorted by y, so edge 0-2 spans the whole height.
    order = np.argsort(py, axis=1)
    rows = np.arange(n)[:, None]
    sx, sy = px[rows, order], py[rows, order]
    first = np.clip(np.ceil(sy[:, 0] - 0.5), 0, height).astype(np.int64)
    last = np.clip(np.ceil(sy[:, 2] - 0.5), 0, height).astype(np.int64)
    nrows = np.maximum(last - first, 0)

    def safe(d):
        return np.where(d == 0, 1.0, d)

    start = 0
    row_total = np.cumsum(nrows)
    while start < n:
        base = row_total[start - 1] if start else 0
        stop = max(int(np.searchsorted(row_total, base + ROW_BATCH, side="right")), start + 1)
        k = nrows[start:stop]
        tri = np.repeat(np.arange(start, stop), k)
        offs = np.cumsum(k) - k
        row = first[tri] + np.arange(len(tri)) - np.repeat(offs, k)
        start = stop
        if not len(tri):
            continue
        yc = row + 0.5
        x0, y0, x1, y1, x2, y2 = (sx[tri, 0], sy[tri, 0], sx[tri, 1], sy[tri, 1],
                                  sx[tri, 2], sy[tri, 2])
        long_edge = x0 + (yc - y0) * (x2 - x0) / safe(y2 - y0)
        short_edge = np.where(yc < y1,
                              x0 + (yc - y0) * (x1 - x0) / safe(y1 - y0),
                              x1 + (yc - y1) * (x2 - x1) / safe(y2 - y1))
        left = np.clip(np.ceil(np.minimum(long_edge, short_edge) - 0.5), 0, width)
        right = np.clip(np.ceil(np.maximum(long_edge, short_edge) - 0.5), 0, width)
        left, ncols = left.astype(np.int64), np.maximum(right - left, 0).astype(np.int64)

        col_total = np.cumsum(ncols)
        s = 0
        while s < len(tri):
            b = col_total[s - 1] if s else 0
            e = max(int(np.searchsorted(col_total, b + PIXEL_BATCH, side="right")), s + 1)
            c = ncols[s:e]
            t = np.repeat(tri[s:e], c)
            co = np.cumsum(c) - c
            col = np.repeat(left[s:e], c) + np.arange(len(t)) - np.repeat(co, c)
            r = np.repeat(row[s:e], c)
            s = e
            if not len(t):
                continue
            d = depth[t, 0] + gx[t] * (col + 0.5 - px[t, 0]) + gy[t] * (r + 0.5 - py[t, 0])
            d = np.clip(d, dmin[t], dmax[t]).astype(np.float32)
            pix = r * width + col
            np.maximum.at(zbuf, pix, d)
            won = zbuf[pix] == d
            ibuf[pix[won]] = t[won]
    return zbuf.reshape(height, width), ibuf.reshape(height, width)


def box_blur(a: np.ndarray, radius: int) -> np.ndarray:
    """Mean over a (2 * radius + 1) square, edges repeated."""
    for axis in (0, 1):
        pad = [(0, 0), (0, 0)]
        pad[axis] = (radius + 1, radius)
        c = np.cumsum(np.pad(a, pad, mode="edge"), axis=axis, dtype=np.float64)
        n = a.shape[axis]
        hi = np.take(c, np.arange(2 * radius + 1, 2 * radius + 1 + n), axis=axis)
        lo = np.take(c, np.arange(0, n), axis=axis)
        a = (hi - lo) / (2 * radius + 1)
    return a


def render(verts: np.ndarray, colours: np.ndarray, az: float, el: float,
           width: int, height: int) -> Image.Image:
    cam = camera(az, el)
    W, H = width * SUPERSAMPLE, height * SUPERSAMPLE

    # Project, then fit the model to the canvas.
    p = verts @ cam.T
    lo, hi = p.reshape(-1, 3).min(axis=0), p.reshape(-1, 3).max(axis=0)
    border = MARGIN * min(W, H)
    scale = min((W - 2 * border) / max(hi[0] - lo[0], 1e-9),
                (H - 2 * border) / max(hi[1] - lo[1], 1e-9))
    px = (p[..., 0] - (lo[0] + hi[0]) / 2) * scale + W / 2
    py = H / 2 - (p[..., 1] - (lo[1] + hi[1]) / 2) * scale
    depth = (p[..., 2] - lo[2]) * scale          # in pixels, 0 at the farthest point

    zbuf, ibuf = rasterise(px, py, depth, W, H)
    hit = ibuf >= 0
    tri = np.where(hit, ibuf, 0)

    # Face normals in camera axes, turned to face the camera.
    normal = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    normal /= np.maximum(np.linalg.norm(normal, axis=1), 1e-30)[:, None]
    normal[normal[:, 2] < 0] *= -1

    # Two lights that follow the camera around the model but stay above it:
    # a key light from the upper left and a weak fill from the right. Given
    # as (right, world z, level towards the camera).
    level = np.array([np.sin(np.radians(az)), -np.cos(np.radians(az)), 0.0])
    frame = np.stack([cam[0], [0.0, 0.0, 1.0], level])

    def lamp(direction):
        d = cam @ (np.array(direction) @ frame)
        return np.clip(normal @ (d / np.linalg.norm(d)), 0, None)

    face_light = 0.38 + 0.78 * lamp([-0.35, 0.75, 0.55]) + 0.10 * lamp([0.6, 0.2, 0.6])
    light = face_light[tri]

    # Darken hollows: where a pixel lies behind the average depth around it.
    zbuf = np.where(hit, zbuf, 0.0).astype(np.float64)
    z, weight = zbuf, hit.astype(np.float64)
    radius = max(2, round(0.012 * max(W, H)))
    for _ in range(2):
        z, weight = box_blur(z, radius), box_blur(weight, radius)
    around = z / np.maximum(weight, 1e-6)
    hollow = np.clip((around - zbuf) / (6.0 * radius), 0, 1)
    light = light * (1 - 0.55 * np.where(hit, hollow, 0.0))

    # Lines at outlines, steps in depth and creases.
    n_img = normal[tri]
    line = np.zeros((H, W), dtype=bool)
    cos_crease = np.cos(np.radians(CREASE_DEG))
    for dy, dx in ((0, 1), (1, 0)):
        a = (slice(0, H - dy), slice(0, W - dx))
        b = (slice(dy, H), slice(dx, W))
        ha, hb = hit[a], hit[b]
        both = ha & hb & (ibuf[a] != ibuf[b])
        dz = np.where(both, zbuf[b] - zbuf[a], 0.0)
        na, nb = n_img[a], n_img[b]
        # Distance of each pixel's surface point from the other pixel's plane.
        step_a = np.abs(na[..., 0] * dx - na[..., 1] * dy + na[..., 2] * dz)
        step_b = np.abs(nb[..., 0] * dx - nb[..., 1] * dy + nb[..., 2] * dz)
        crease = np.einsum("...i,...i->...", na, nb) < cos_crease
        edge = (ha != hb) | (both & (crease | (np.maximum(step_a, step_b) > 1.5)))
        line[a] |= edge
        line[b] |= edge

    rgb = (colours[tri].astype(np.float64) / 255.0) * np.clip(light, 0, 1.25)[..., None]
    rgb = np.clip(rgb, 0, 1)
    rgb[line & hit] *= 0.42
    rgb[~hit] = np.array(BACKGROUND) / 255.0
    rgb[line & ~hit] = 0.42 * np.array(BACKGROUND) / 255.0

    # Reduce in linear light.
    lin = rgb ** 2.2
    lin = lin.reshape(height, SUPERSAMPLE, width, SUPERSAMPLE, 3).mean(axis=(1, 3))
    out = np.round(255.0 * lin ** (1 / 2.2)).astype(np.uint8)
    return Image.fromarray(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("files", nargs="+", type=Path, metavar="FILE.stl")
    ap.add_argument("--az", type=float, default=-30.0, help="camera azimuth in degrees (default -30)")
    ap.add_argument("--el", type=float, default=38.0, help="camera elevation in degrees (default 38)")
    ap.add_argument("--size", default="1200x900", help="picture size in pixels (default 1200x900)")
    ap.add_argument("-o", "--output", type=Path, help="output file, for a single input")
    args = ap.parse_args()
    if args.output and len(args.files) > 1:
        ap.error("-o takes a single input file")
    try:
        width, height = (int(v) for v in args.size.lower().split("x"))
    except ValueError:
        ap.error("--size takes WIDTHxHEIGHT, such as 1200x900")

    status = 0
    for path in args.files:
        try:
            verts, colours = load_stl(path)
        except (OSError, ValueError) as err:
            print(f"{path}: {err}", file=sys.stderr)
            status = 1
            continue
        if not len(verts):
            print(f"{path}: no triangles", file=sys.stderr)
            status = 1
            continue
        out = args.output or path.with_suffix(".png")
        render(verts, colours, args.az, args.el, width, height).save(out, optimize=True)
        print(f"{out}: {width} x {height}, {len(verts):,} triangles, "
              f"az {args.az:g}, el {args.el:g}")
    return status


if __name__ == "__main__":
    sys.exit(main())
