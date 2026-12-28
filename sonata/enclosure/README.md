# Sonata One case

A 3D-printable case for the Sonata One board. It has two parts: a base that
the board drops into, and a lid with an open hexagonal mesh that snaps on top.
It needs no screws or other hardware. The connectors and slide switches on the
board's edges each have an opening, and the rest of the board stays visible
under the mesh.

![Version 0.3 printed in PLA, closed over a board](sonata-case-v0.3-pla.png)

Version 0.3 printed in PLA with a board inside, seen from the front. The base
has been adjusted twice since this print; see [Versions](#versions).

## In brief

- **Size:** 128 × 83 × 24 mm when closed.
- **Parts:** two prints, a base and a lid.
- **Board:** not fastened. It stands on the floor of the base on the 3 mm
  rubber feet it is supplied with, and the closed lid keeps it from lifting
  out.
- **Lid:** held by two hooks on its front edge, and located by a lip that sits
  inside the walls of the base.
- **Status:** printed in PLA and closed over a real board, as the photo shows.
  The owner reports that the current files have been printed too. Read
  [Before you print](#before-you-print).

## Files

| File | What it is |
| --- | --- |
| `sonata-case-v0.3-base.stl` | **Print this.** The base, 128 × 83 × 17 mm |
| `sonata-case-v0.3-lid.stl` | **Print this.** The lid, 128 × 83 × 12 mm |
| `sonata-case-v0.3.step` | Base and lid together for CAD programs, as two solids named `v0.3_base` and `v0.3_lid`. The same shapes as the two STL files |
| `sonata-case-v0.3-pla.png` | The photo above. Its EXIF and XMP metadata were removed |
| `sonata-case-v0.3-base.png`, `sonata-case-v0.3-lid.png`, `sonata-case-v0.1.png` | A picture of each STL file, drawn from the file by [`tools/render-stl.py`](../../tools/render-stl.py). They show the current files, not a print |
| `sonata-case-v0.1.stl` | An earlier work in progress: a base alone, 128 × 83 × 15 mm. Not needed for version 0.3 |

None of these files contains the board or any component. Models of the board
are in the [parent directory](../README.md).

## Printing and assembly

1. Print the base and the lid. Both files are in millimetres.
2. Both are positioned as the case sits when closed, so the lid's flat face is
   on top. Turn the lid over in the slicer if you want that face on the bed.
3. Leave the rubber feet on the board. The base has no standoffs, and the
   openings are placed for a board that stands 3 mm above the floor.
4. Lower the board into the base with its components upward and the Ethernet
   jack in the tall opening of the right-hand wall.
5. Fit the lid with its two hooks at the front, the side with the PMOD
   sockets. They catch in two small windows in the front wall.

The print in the photo is PLA. No other print settings are recorded.

## What you can reach with the case closed

Sides are named as you look down on the board with the PMOD sockets towards
you and the display on the right, which is also the view in the photo.

                                BACK
          +----------------------------------------------------+
          |  ^ E1                      ^ User USB              |
          |                                         Ethernet > |
          | < Main USB                                         |
    LEFT  |                                    +-------------+ |  RIGHT
          | < Bitstream switch                 |   display   | |
          |                                    +-------------+ |
          |                                          microSD > |
          |                                          Qwiic 1 > |
          |  v SW App  v Qwiic 0  v PMOD0  v PMOD1   v E3 v E2 |
          +----------------------------------------------------+
                                FRONT

Not to scale. Each arrow points at the wall that has the opening.

| Side | Openings |
| --- | --- |
| Left | Main USB (USB-C, J2) and the "Bitstream" slide switch (SW3) |
| Right | Ethernet jack (J3), microSD slot (SD1, on the underside of the board) and Qwiic 1 (J7) |
| Back | The two-way terminal block (E1: GND, +5V) and User USB (USB-C, J6) |
| Front | The "SW App" slide switch (SW7), Qwiic 0 (J1), both PMOD sockets, and the RS485 and RS232 terminal blocks (E3, E2) |
| Underneath | Two holes in the floor for the underside DIP switches (SW1, SW2) |
| Top | A window over the display. The rest of the lid is open mesh |

Everything else on the top of the board is under the mesh, visible but with no
opening of its own: the Raspberry Pi, Arduino and mikroBUS headers, the JTAG
headers, the joystick, the buttons and the top-side DIP switches.

## Before you print

- **The photo shows an earlier base.** Since that print, one hook window was
  made taller and both Qwiic openings were made larger. The owner reports that
  the current base has been printed as well; the photo has not been retaken.
- **The Ethernet opening is tight in the models.** The modelled jack overlaps
  the sill of its opening by 0.5 mm. The printed case closes over a real board
  all the same.
- **A few parts could not be checked.** The board models lack capacitor C5,
  headers P8 to P10 and button SW9, so their clearance was not compared with
  the case. C5 is the tall one: it has to be shorter than the 15.45 mm between
  the board and the lid.
- **Nothing clamps the board.** It rests on its feet with 0.2 mm of room
  around it.

## Versions

Every export of the base since version 0.3 has kept the same file name. If
your copy of the base or of the STEP file is from before 2026-12-27, download
it again.

| Date | What changed | Files |
| --- | --- | --- |
| 2026-12-19 | Version 0.1: a base alone, work in progress | `sonata-case-v0.1.stl` |
| 2026-12-21 | Version 0.3: a base and a snap-fit lid. The photo was taken before the two changes below | base, lid, STEP |
| 2026-12-21 | Base exported again. The hook window at the front right (board x 117.6 to 122.0) is 0.5 mm taller, which removed a 0.3 mm overlap with the lid's hook | base, STEP |
| 2026-12-27 | Base exported again so that a Qwiic connector fits. The Qwiic 0 opening grew by 0.5 mm on every side, from 7.0 × 3.9 to 8.0 × 4.9 mm. The Qwiic 1 opening grew by 0.5 mm at each end and at the top, from 6.7 × 3.4 to 7.7 × 3.9 mm | base, STEP |

The lid has not changed since it was first published. There is no version 0.2
in this repository.

## Dimensions

This part is for changing the design or checking it against a board. The
numbers were measured from the meshes at 0.1 mm resolution.

### Coordinates

Positions along the board use the board coordinates defined in
[`../README.md`](../README.md#coordinate-frame-and-board-facts): origin at the
back left corner, x to the right, y towards the front. So the left wall is at
x = 0, the right wall at x = 125, the back wall at y = 0 and the front wall at
y = 80.

Heights use the case's own frame, which all the case files share: z = 0 is the
underside of the base. The base runs from z = 0 to 17 and the lid from z = 12
to 24. Everything is in millimetres.

This is not the frame of the board models. To place a board model in the case:

    x_case = x_model − 125        x_case = x_board − 38.9989
    y_case = y_model + 105        y_case = 39.9964 − y_board
    z_case = z_model + 5

This puts the board outline in the middle of the cavity and lines the openings
up with their parts. The z offset is the height the openings were cut for: the
board's bottom face at z = 5.0, which is 3.0 mm above the floor, and its top
face at z = 6.55.

### Base

- Floor 2.0 mm thick, walls 1.3 mm thick, rim at z = 17.
- The cavity is 125.4 × 80.4 mm, which leaves 0.2 mm around the 125 × 80 mm
  board outline.
- The floor is flat, with no standoffs, ledges, bosses or screw holes.
- Two holes through the floor give access to the underside DIP switches:
  7.7 × 13.2 mm under SW2 (board x 11.6 to 19.3, y 55.1 to 68.3) and
  7.7 × 8.2 mm under SW1 (board x 34.2 to 41.9, y 57.5 to 65.7).

Openings in the walls. "Along the wall" is in board coordinates and z is in
the case frame.

| Side | For | Along the wall | z | Width × height |
| --- | --- | --- | --- | --- |
| Left | J2, USB-C "Main USB" | y 10.5 to 20.5 | 6.5 to 10.8 | 10.0 × 4.3 |
| Left | SW3, slide switch "Bitstream" | y 25.5 to 36.4 | 6.3 to 9.4 | 10.9 × 3.1 |
| Right | J3, Ethernet jack | y 1.4 to 18.4 | 7.05 to 17.0, open at the rim | 17.0 × 9.95 |
| Right | SD1, microSD slot (underside) | y 45.2 to 61.6 | 2.9 to 6.2 | 16.4 × 3.3 |
| Right | J7, Qwiic 1 | y 66.0 to 73.7 | 7.0 to 10.9 | 7.7 × 3.9 |
| Back | E1, terminal block | x 8.6 to 16.6 | 6.6 to 12.1 | 8.0 × 5.5 |
| Back | J6, USB-C "User USB" | x 92.8 to 102.7 | 6.6 to 10.8 | 9.9 × 4.2 |
| Front | SW7, slide switch "SW App" | x 10.3 to 20.6 | 6.6 to 9.5 | 10.3 × 2.9 |
| Front | J1, Qwiic 0 | x 23.6 to 31.6 | 6.1 to 11.0 | 8.0 × 4.9 |
| Front | PMOD0 and PMOD1 | x 36.0 to 75.6 | 6.5 to 12.5 | 39.6 × 6.0 |
| Front | E3 and E2, terminal blocks | x 94.5 to 116.5 | 6.6 to 12.1 | 22.0 × 5.5 |

The front wall also has two small windows that take the lid's hooks, both
from z = 11.8 to 13.2: 6.4 × 1.4 mm at board x 5.8 to 12.2 and 4.4 × 1.4 mm at
board x 117.6 to 122.0.

Inside the front wall a reinforcing rib 0.5 mm deep runs from board x 34.0 to
117.0 at z 12.5 to 14.0. Between the PMOD and terminal block openings (board
x 75.6 to 94.5) it continues down to z = 5.6.

### Lid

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
  It is interrupted beside header J5 (board y 39.1 to 73.2 on the left side)
  and at the Ethernet jack.
- Two hooks on the front side, 6 mm and 4 mm wide, hang from the lip. Each
  ends in a catch from z = 12 to 13 that engages a window in the base, with
  0.2 mm to spare above and below. The other three sides have the lip only.

### Fit against the board models

Checked by placing the part boxes from [`../parts.tsv`](../parts.tsv) and the
populated mesh `../sonata-one-model.stl` in the case frame. This compares
models with models. The photo shows that a printed case closes over a real
board, and the owner's reports from that print are marked as such below.

The check was made on the base of 2026-12-21. The current base differs from it
only in the two Qwiic openings, where material was removed and none was added,
so the results still hold.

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
- **Qwiic openings.** Each is wider than the modelled connector by at least
  0.6 mm on each side, and its top edge is at least 1.3 mm above the
  connector's. The model is of the connector on the board, not of a cable's
  plug.

Two places where the case overlaps the board models:

1. The modelled Ethernet jack overhangs the board edge from the level of the
   board's top face, z = 6.55. The sill of its opening is at z = 7.05, an
   overlap of 0.5 mm.
2. The reinforcing rib inside the front wall stands 0.3 mm inside the nominal
   board outline where it reaches down to z = 5.6, at board x 75.6 to 94.5.
   The owner reports that it does not interfere with the board in the printed
   case.

Not checked, because the board models lack these parts (see
[`../README.md`](../README.md#what-the-models-do-not-show)): capacitor C5,
headers P8 to P10 and button SW9.

## How it was made

Designed by the repository owner and exported from Autodesk CAD software: the
STEP and STL headers name Autodesk Translation Framework v15.17.0.0. The STEP
header's author and organisation fields are empty. Its description field reads
"KiCad electronic assembly" and its name field `sonata-case-v0.3.step.step`,
but the file holds only the two case solids.

The CAD source is not in this repository, and no script in `../tools/` produces
these files. A change to the case arrives as a new export from the owner's CAD
program.

## Checking

    sonata/tools/check-models.py sonata/enclosure/*.stl

confirms that a case file contains no board geometry. For each of the three
meshes it prints:

    sonata-case-v0.3-base.stl:
      board      MISSING
      key parts  0 of 31   missing: E1 E2 E3 J1 J2 J3 J4 J5 J6 J7 LCD1 P1 P2 P3 P4 P5 P6 P7 P11 P12 PMOD0 PMOD1 SD1 SW1 SW2 SW3 SW4 SW5 SW6 SW7 SW8
      other      0 of 412

For a case file that is the expected result.

| Mesh | Triangles | Volume |
| --- | --- | --- |
| `sonata-case-v0.3-base.stl` | 10,496 | 27.8 cm³ |
| `sonata-case-v0.3-lid.stl` | 2,698 | 12.8 cm³ |
| `sonata-case-v0.1.stl` | 860 | 26.7 cm³ |

Each mesh is a binary STL, closed (every edge is shared by exactly two
triangles) and a single body.

The STEP file has two solids and 633 faces: `v0.3_base` with 229 and
`v0.3_lid` with 404. Its timestamp is 2026-12-27. It matches the meshes: all
323 corner points of its base and all 785 of its lid are also corner points of
the corresponding mesh.

## License

The case design and the photo are the repository owner's original work, made
available under [CC BY 4.0](../../LICENSE). These files include no third-party
models.
