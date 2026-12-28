# Waveguide gauge, WR-19 to WR-51

A flat gauge for six sizes of rectangular waveguide. It is a hexagonal plate
with a tab on each side. Each tab is 0.1 mm narrower than the inside width of
one waveguide size, and a raised number beside it gives that size.

![The gauge, drawn from the STL file](wg-gauge-wr19-wr-51.png)

## Files

| File | What it is |
| --- | --- |
| `wg-gauge-wr19-wr-51.stl` | The gauge, as a binary STL in millimetres |
| `wg-gauge-wr19-wr-51.png` | The picture above, drawn from the STL file by [`tools/render-stl.py`](../../tools/render-stl.py) |

## Tabs

| Marked | Tab width | Waveguide | Inside width of that waveguide |
| --- | --- | --- | --- |
| 19 | 4.675 mm | WR-19 | 4.775 mm (0.188 in) |
| 22 | 5.590 mm | WR-22 | 5.690 mm (0.224 in) |
| 28 | 7.012 mm | WR-28 | 7.112 mm (0.280 in) |
| 34 | 8.536 mm | WR-34 | 8.636 mm (0.340 in) |
| 42 | 10.568 mm | WR-42 | 10.668 mm (0.420 in) |
| 51 | 12.854 mm | WR-51 | 12.954 mm (0.510 in) |

The tab widths were measured from the mesh. The last column is the standard
inside width of each size, its longer inside dimension. Every tab is 0.100 mm
under it, which is 0.05 mm of room on each side.

## Dimensions

Measured from the mesh.

- 47.9 × 50.0 × 3.0 mm overall. Each tab ends 25 mm from the middle of the
  plate.
- The plate is 2.2 mm thick. That is less than the shorter inside dimension of
  the smallest of the six sizes, 2.388 mm for WR-19.
- The numbers stand 0.8 mm above the plate, which gives the 3.0 mm. They are on
  the body, between 12.9 and 17.0 mm from the middle. The straight sides of
  the tabs begin further out, so the numbers are clear of them.
- The straight sides of the tabs are 6.0 to 8.9 mm long. The wider the tab,
  the longer they are.
- The top edge of the plate is rounded by 0.5 mm and the bottom edge has a
  0.25 mm bevel, so a tab has its full width from 0.25 to 1.7 mm above the
  underside.
- A hexagonal hole about 14 mm across is in the middle.
- In the file the plate lies flat, with its underside at z = 0, the numbers on
  top and its middle near x = 0, y = 0.

## Status

This is the design as exported. Whether it has been printed, in what material
and with what result is not recorded here. A tab has 0.05 mm of room on each
side in a waveguide of its own size, so a print that comes out wider than
drawn by more than that will not enter.

## How it was made

Designed by the repository owner and exported from Autodesk CAD software: the
STL header names Autodesk Translation Framework v15.17.0.0. The CAD source is
not in this repository, and no script here produces the file. A change arrives
as a new export from the owner.

## Checking

The mesh is a binary STL of 6,862 triangles, closed (every edge is shared by
exactly two triangles), a single body, with a volume of 2.57 cm³.
`sonata/tools/check-models.py` looks for the Sonata board and does not apply
to this file.

    tools/render-stl.py --el 58 rf/waveguide/wg-gauge-wr19-wr-51.stl

draws the picture again.

## License

The gauge is the repository owner's original work, made available under
[CC BY 4.0](../../LICENSE). It includes no third-party models.
