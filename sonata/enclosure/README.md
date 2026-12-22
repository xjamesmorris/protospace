# Sonata One case

A two-part, 3D-printable case for the Sonata One board: a base that the board
drops into, and a snap-fit lid with an open hexagonal mesh. It is meant for
general use. The connectors and slide switches that face outward from the
board's edges each have an opening, and the rest of the top side stays visible
under the mesh.

![Version 0.3 printed in PLA, closed over a board](sonata-case-v0.3-pla.png)

The photo shows version 0.3 printed in PLA with a board inside, seen from the
y = 80 edge of the board.

| File | Format | Contents |
| --- | --- | --- |
| `sonata-case-v0.3.step` | STEP | Base and lid as two solids, `v0.3_base` and `v0.3_lid`, in their assembled positions |
| `sonata-case-v0.3-base.stl` | STL (binary) | The base: 128 × 83 × 17 mm, 10,476 triangles, 27.8 cm³ |
| `sonata-case-v0.3-lid.stl` | STL (binary) | The lid: 128 × 83 × 12 mm, 2,698 triangles, 12.8 cm³ |
| `sonata-case-v0.3-pla.png` | PNG | The photo above. Its EXIF and XMP metadata were removed |
| `sonata-case-v0.1.stl` | STL (binary) | Earlier work in progress: a base alone, 128 × 83 × 15 mm, 860 triangles |

Version 0.3 is the current one. There is no version 0.2 in this repository.
Its base and STEP file were exported again on 2026-12-21 with one change: the
hook window at board x 117.6 to 122.0 is 0.5 mm taller, which removed a 0.3 mm
overlap with the lid's hook. The lid is unchanged. The photo was taken before
that change.
Each mesh is closed (every edge is shared by exactly two triangles) and is a
single body. None of these files contains the board or any component model.

The numbers below were measured from the meshes at 0.1 mm resolution. Positions
along the board use the board coordinates defined in
[`../README.md`](../README.md#coordinate-frame-and-board-facts): origin at the
top-left corner, x to the right, y downward.

## Frame

All files are in millimetres and share one frame, with the base and lid where
they sit when assembled: the base from z = 0 to 17, the lid from z = 12 to 24.
Assembled, the case is 128 × 83 × 24 mm.

This is not the frame of the board models. To place a board model in the case:

    x_case = x_model − 125        x_case = x_board − 38.9989
    y_case = y_model + 105        y_case = 39.9964 − y_board
    z_case = z_model + 5

This puts the board outline in the middle of the cavity and lines the openings
up with their parts. The z offset is the height the openings were cut for: the
board's bottom face at z = 5.0, which is 3.0 mm above the floor, and its top
face at z = 6.55. The board stands on the rubber feet it is supplied with,
which are 3 mm high.

## Base

- Floor 2.0 mm thick, walls 1.3 mm thick, rim at z = 17.
- The cavity is 125.4 × 80.4 mm, which leaves 0.2 mm around the 125 × 80 mm
  board outline.
- The floor is flat, with no standoffs, ledges, bosses or screw holes. The
  board stands on it on its own rubber feet.
- Two holes through the floor give access to the underside DIP switches:
  7.7 × 13.2 mm under SW2 (board x 11.6 to 19.3, y 55.1 to 68.3) and
  7.7 × 8.2 mm under SW1 (board x 34.2 to 41.9, y 57.5 to 65.7).

Openings in the walls. "Along" is the extent along that edge of the board, and
z is in the case frame. The sills of the top-side openings are at the level of
the board's top face.

| Wall, by board edge | For | Along | z | Width × height |
| --- | --- | --- | --- | --- |
| x = 0 | J2, USB-C "Main USB" | y 10.5 to 20.5 | 6.5 to 10.8 | 10.0 × 4.3 |
| x = 0 | SW3, slide switch "Bitstream" | y 25.5 to 36.4 | 6.3 to 9.4 | 10.9 × 3.1 |
| x = 125 | J3, Ethernet jack | y 1.4 to 18.4 | 7.05 to 17.0, open at the rim | 17.0 × 9.95 |
| x = 125 | SD1, microSD slot (underside) | y 45.2 to 61.6 | 2.9 to 6.2 | 16.4 × 3.3 |
| x = 125 | J7, Qwiic 1 | y 66.5 to 73.2 | 7.0 to 10.4 | 6.7 × 3.4 |
| y = 0 | E1, terminal block | x 8.6 to 16.6 | 6.6 to 12.1 | 8.0 × 5.5 |
| y = 0 | J6, USB-C "User USB" | x 92.8 to 102.7 | 6.6 to 10.8 | 9.9 × 4.2 |
| y = 80 | SW7, slide switch "SW App" | x 10.3 to 20.6 | 6.6 to 9.5 | 10.3 × 2.9 |
| y = 80 | J1, Qwiic 0 | x 24.1 to 31.1 | 6.6 to 10.5 | 7.0 × 3.9 |
| y = 80 | PMOD0 and PMOD1 | x 36.0 to 75.6 | 6.5 to 12.5 | 39.6 × 6.0 |
| y = 80 | E3 and E2, terminal blocks | x 94.5 to 116.5 | 6.6 to 12.1 | 22.0 × 5.5 |

The y = 80 wall also has two small windows that take the lid's hooks, both
from z = 11.8 to 13.2: 6.4 × 1.4 mm at board x 5.8 to 12.2 and 4.4 × 1.4 mm at
board x 117.6 to 122.0. Inside the same wall a rib 0.5 mm deep runs
from board x 34.0 to 117.0 at z 12.5 to 14.0, and between the PMOD and terminal
block openings (board x 75.6 to 94.5) it continues down to z = 5.6. The rib
reinforces the wall around those openings.

## Lid

- Top plate 2.0 mm thick, from z = 22 to 24. It is a mesh of hexagons 14.0 mm
  across corners with ribs 1.9 mm wide. Counting the display window, 64% of
  the plate is open.
- A window of 32.2 × 37.8 mm over the display, at board x 91.3 to 123.5,
  y 20.7 to 58.5. The display model occupies board x 90.1 to 124.7,
  y 19.2 to 66.1.
- The outer wall is 2.3 mm thick and rests on the base's rim at z = 17. It has
  a notch for the Ethernet jack, board y 1.4 to 18.4, up to z = 21.4, which
  continues the opening in the base.
- A lip 1.0 mm thick reaches 2.0 mm down inside the base's walls, to z = 15.
  It is interrupted beside header J5 (board y 39.1 to 73.2 on the x = 0 side)
  and at the Ethernet jack.
- Two hooks on the y = 80 side, 6 mm and 4 mm wide, hang from the lip. Each
  ends in a catch from z = 12 to 13 that engages a window in the base, with
  0.2 mm to spare above and below. The other three sides have the lip only.

Everything on the board's top side that has no wall opening (the Raspberry Pi,
Arduino and mikroBUS headers, the JTAG headers, the joystick, the buttons and
the DIP switches) is under the mesh.

## Fit against the board models

Checked by placing the part boxes from [`../parts.tsv`](../parts.tsv) and the
populated mesh `../sonata-one-model.stl` in the case frame. This compares
models with models. The photo shows that a printed case closes over a real
board, and the owner's reports from that print are marked as such below.

- **Headroom.** The lid's underside is 15.45 mm above the board's top face.
  The tallest modelled part, the Ethernet jack, is 13.8 mm, which leaves
  1.6 mm.
- **Underside.** There is 3.0 mm between the floor and the board. The deepest
  underside parts, DIP switches SW1 and SW2 at 2.7 mm, sit over the floor
  holes.
- **Support.** The board stands on the floor on its rubber feet. The owner
  reports that the feet are 3 mm high, which matches the 3.0 mm the openings
  were cut for. The feet are not in the board models.
- **Base and lid.** The two do not overlap anywhere.
- **Lid.** No part box touches the lid. The lip passes 0.04 mm above the
  outer edges of terminal blocks E1, E2 and E3, so the closed lid limits how
  far the board can lift.

Two places where the case overlaps the board models:

1. The modelled Ethernet jack overhangs the board edge from the level of the
   board's top face, z = 6.55. The sill of its opening is at z = 7.05, an
   overlap of 0.5 mm.
2. The reinforcing rib inside the y = 80 wall stands 0.3 mm inside the nominal
   board outline where it reaches down to z = 5.6, at board x 75.6 to 94.5.
   The owner reports that it does not interfere with the board in the printed
   case.

Not checked, because the board models lack these parts (see
[`../README.md`](../README.md#what-the-models-do-not-show)): capacitor C5,
headers P8 to P10 and button SW9. C5 is the one that matters: it must be
shorter than the 15.45 mm of headroom.

## Printing

The photo shows version 0.3 printed in PLA. Print settings are not recorded.
Both meshes are in their assembled positions, so the lid's flat face is its
top, at z = 24.

## How it was made

Designed by the repository owner and exported from Autodesk CAD software: the
STEP and STL headers name Autodesk Translation Framework v15.17.0.0. The STEP
header's author and organisation fields are empty.

The CAD source is not in this repository, and no script in `../tools/` produces
these files. A change to the case means a new export from CAD, published as a
new version beside the existing files.

## Checking

    sonata/tools/check-models.py sonata/enclosure/*.stl

confirms that a case file contains no board geometry. For each of the three
meshes it prints:

    sonata-case-v0.3-base.stl:
      board      MISSING
      key parts  0 of 31   missing: E1 E2 E3 J1 J2 J3 J4 J5 J6 J7 LCD1 P1 P2 P3 P4 P5 P6 P7 P11 P12 PMOD0 PMOD1 SD1 SW1 SW2 SW3 SW4 SW5 SW6 SW7 SW8
      other      0 of 412

For a case file that is the expected result. The STEP file has two solids and
633 faces; their vertices span the same boxes as the two version 0.3 meshes.

## License

The case design and the photo are the repository owner's original work, made
available under [CC BY 4.0](../../LICENSE). These files include no third-party
models.
