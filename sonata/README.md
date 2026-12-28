# Sonata One board models

3D models of the Sonata One development board (125 × 80 mm), for designing
enclosures and fixtures around it.

| File | Format | Contents |
| --- | --- | --- |
| `sonata-one-model-pcb.step` | STEP | The bare PCB, without components |
| `sonata-one-model-reduced.step` | STEP | The PCB with 30 of the 31 key parts. Processed in Autodesk CAD software, which named the parts by model, not by reference designator. **Terminal block E3 is missing from this file.** |
| `sonata-one-model-reduced-kicad.step` | STEP | The PCB with all 31 key parts, exported straight from KiCad. Parts are named by reference designator (`J2`, `SW8`, …) |
| `sonata-one-model.stl` | STL (binary) | Mesh of the fully populated board: the PCB and all 443 modelled parts, 569,832 triangles |
| `sonata-one-model.png` | PNG | A picture of `sonata-one-model.stl`, in the colours stored in that file |
| `parts.tsv` | TSV | Every modelled part: reference designator, key flag, side, model name and bounding box |

The key parts are the ones that shape an enclosure: connectors, headers,
switches and the display. They are listed [below](#key-parts).

A printable case designed around the board is in [`enclosure/`](enclosure/),
with its own README.

All files are in millimetres and share one coordinate frame.

## Coordinate frame and board facts

The models keep the frame KiCad exported them in:

- x is KiCad's x, y is KiCad's y negated, z points up from the board.
- z = 0 is the bottom face of the board.
- The board's top-left corner (seen from the component side) is at
  x = 86.0011, y = −65.0036.

Positions in this document use **board coordinates**: origin at that top-left
corner, x to the right, y downward, as the board is drawn from the top.

    x_board = x_model − 86.0011
    y_board = −65.0036 − y_model

Board facts, read from the KiCad project:

- Outline 125.000 × 80.000 mm; all four corners have a 1.27 mm radius.
- The board body in the models is 1.465 mm thick, because outer copper and
  solder mask are not modelled. The KiCad stackup totals 1.555 mm and the
  fabrication notes call for 1.6 mm.
- Top-side parts sit on the plane z = 1.55; underside parts hang from
  z = −0.085. Heights below are measured from those planes.
- Seven M3 mounting holes, 3.1 mm drill, at board coordinates (4, 4), (4, 76),
  (121, 76), (29, 5), (87, 5), (29, 54) and (87, 54). The last four form the
  58 × 49 mm Raspberry Pi HAT pattern. There is no hole in the top-right
  corner, where the Ethernet jack sits.
- Envelope of the populated model: 13.8 mm above the top face (the Ethernet
  jack), 2.7 mm below the bottom face (the underside DIP switches), and
  2.9 mm past the right-hand edge (the Ethernet jack again).

## Key parts

Board coordinates in mm. "Above" is the height over the top face; "Below" is
how far the part, including through-hole pins, reaches under the bottom face.

| Ref | Part | Side | x | y | Above | Below |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | 2-way terminal block (silk: GND, +5V) | top | 8.7 to 16.6 | 0.5 to 7.3 | 8.4 | 1.9 |
| E2 | 3-way terminal block, RS232 | top | 105.0 to 116.4 | 72.8 to 79.7 | 8.4 | 1.9 |
| E3 | 3-way terminal block, RS485 | top | 94.5 to 105.9 | 72.8 to 79.7 | 8.4 | 1.9 |
| J1 | Qwiic connector 0 | top | 24.6 to 30.6 | 74.3 to 79.3 | 3.0 | 0.0 |
| J2 | USB-C, "Main USB" | top | 0.0 to 7.5 | 10.5 to 20.1 | 3.3 | 0.0 |
| J3 | RJ45 Ethernet jack | top | 106.3 to 127.9 | 1.6 to 17.8 | 13.8 | 1.7 |
| J4 | 2×5 1.27 mm header, "Ibex JTAG" | top | 25.3 to 31.7 | 58.6 to 64.5 | 6.1 | 0.0 |
| J5 | 2×10 shrouded header, "Ibex JTAG" | top | 0.5 to 9.4 | 39.4 to 72.4 | 9.3 | 1.8 |
| J6 | USB-C, "User USB" | top | 93.0 to 102.5 | 0.1 to 7.7 | 3.3 | 0.0 |
| J7 | Qwiic connector 1 | top | 119.7 to 124.6 | 66.6 to 72.6 | 3.0 | 0.0 |
| LCD1 | 1.8" TFT display | top | 90.1 to 124.7 | 19.2 to 66.1 | 2.5 | 0.0 |
| P1 | Arduino socket, 1×8 | top | 65.4 to 85.7 | 9.6 to 12.1 | 4.6 | 1.3 |
| P2 | Arduino socket, 1×8 | top | 47.6 to 67.9 | 57.8 to 60.4 | 4.6 | 1.3 |
| P3 | 2×20 pin header (Raspberry Pi pattern) | top | 32.6 to 83.4 | 2.5 to 7.5 | 9.6 | 1.4 |
| P4 | Arduino socket, 1×10 | top | 38.5 to 63.9 | 9.6 to 12.1 | 4.6 | 1.3 |
| P5 | Arduino socket, 1×6 | top | 70.5 to 85.7 | 57.8 to 60.4 | 4.6 | 1.3 |
| P6 | mikroBUS socket, 1×8 | top | 58.3 to 78.6 | 40.7 to 43.2 | 4.6 | 1.3 |
| P7 | mikroBUS socket, 1×8 | top | 58.3 to 78.6 | 17.8 to 20.4 | 4.6 | 1.3 |
| P11 | 2×3 pin header | top | 83.4 to 88.4 | 29.9 to 37.5 | 7.0 | 1.4 |
| P12 | 2×4 pin header, UART | top | 19.5 to 24.5 | 3.4 to 13.5 | 7.0 | 1.4 |
| PMOD0 | PMOD socket, 2×6 right-angle | top | 36.5 to 52.2 | 67.2 to 79.9 | 4.9 | 0.9 |
| PMOD1 | PMOD socket, 2×6 right-angle | top | 59.3 to 75.1 | 67.2 to 79.9 | 4.9 | 0.9 |
| SD1 | microSD slot | bottom | 109.0 to 125.1 | 46.3 to 60.2 | 0.0 | 1.8 |
| SW1 | 4-way DIP switch | bottom | 33.8 to 42.2 | 58.3 to 64.5 | 0.0 | 2.7 |
| SW2 | 8-way DIP switch | bottom | 11.2 to 19.6 | 55.9 to 67.2 | 0.0 | 2.7 |
| SW3 | slide switch, "Bitstream" | top | 0.4 to 5.4 | 25.5 to 36.2 | 1.6 | 0.0 |
| SW4 | 8-way DIP switch (user switches) | top | 10.9 to 20.2 | 17.2 to 39.5 | 5.5 | 0.0 |
| SW5 | push button, "Reset" | top | 37.0 to 44.1 | 58.0 to 64.1 | 5.0 | 0.0 |
| SW6 | 4-way DIP switch | top | 82.1 to 88.4 | 18.7 to 27.1 | 2.7 | 0.0 |
| SW7 | slide switch, "SW App" | top | 10.1 to 20.8 | 74.3 to 79.3 | 1.6 | 0.0 |
| SW8 | 5-way joystick, turned 45° | top | 77.2 to 94.1 | 62.3 to 79.1 | 7.3 | 0.0 |

`parts.tsv` has the same boxes for all 443 parts, in model coordinates.

## What the models do not show

**Parts with no 3D model upstream.** These are on the real board but in none
of the files here. Positions are the extent of their pads.

| Ref | Part | Side | x | y |
| --- | --- | --- | --- | --- |
| C5 | 680 µF electrolytic capacitor: an 8 mm circle on the silkscreen, a tall can on the real board | top | 11.6 to 15.1 | 12.8 |
| P8 | 2×3 pin header | top | 53.2 to 58.3 | 67.4 to 69.9 |
| P9 | 1×4 pin header, "RP2040 Debug" | top | 36.2 to 43.9 | 53.6 |
| P10 | 2×3 pin header, "FPGA JTAG" | top | 28.5 to 33.6 | 67.5 to 70.0 |
| SW9 | push button, "RP2040 Boot" | top | 28.1 to 30.3 | 11.8 to 15.9 |
| LED1, LED2 | RGB LEDs, 5 × 5 mm | top | 91.2 to 104.2 | 11.4 to 14.6 |
| L1, L2 | 4.7 µH inductors | top | near 67 | 23 to 39 |
| U4 | FPGA, 324-ball BGA | top | 37.6 to 51.2 | 16.8 to 30.4 |
| U5, U20, U21, X2, Y1, Y3 | ICs and crystals | bottom | | |

C5 and the pin headers matter for an enclosure. Measure them on a real board.

**Other cautions**

- **Display height.** The LCD model sits flush on the board, with parts of it
  drawn up to 0.57 mm inside the board. A real display probably stands higher
  than the 2.5 mm shown. Measure before fixing a window height.
- **U12** (a 4 × 4 mm chip on the underside, in the STL only) is a substitute:
  KiCad's `HVQFN-24-1EP_4x4mm_P0.5mm_EP2.1x2.1mm` model standing in for the
  `…EP2.5x2.5mm` model the board asks for, which the KiCad 10 library does not
  contain.
- **Rubber feet.** The board is supplied with rubber feet on its underside,
  3 mm high according to the owner. They are in none of the models, and their
  positions are not recorded here.
- **Not checked against a physical board.** Upstream's production Gerbers come
  from the Altium design; the KiCad project these models derive from is a port.

## How the models were made

1. Source: [newaetech/sonata-pcb](https://github.com/newaetech/sonata-pcb) at
   commit `13b8a6d5ed6a8840c6531ddc280e8afb6903ce11`, board file
   `sonata-one/sonata_kicad_project/SONATA-ONE.kicad_pcb`.
2. That board file refers to component models in a folder
   (`ALTIUM_EMBEDDED_MODELS/`) the upstream repository does not include. The 50
   models were recovered from the original Altium board file,
   `sonata-one/sonata_altium_project/cheriot-test.PcbDoc`, with
   `tools/altium_extract_models.py`.
3. U12's model was substituted as described above.
4. Header P12 was corrected. Upstream places its model upside down and 7.62 mm
   off its pads; `tools/p12-model-transform.patch` gives it the transform of
   its correctly placed sibling P11.
5. The board was exported with `kicad-cli pcb export step --subst-models`
   (KiCad 10.0.8). `sonata-one-model-reduced-kicad.step` is that export,
   limited to the key parts.
6. `sonata-one-model-pcb.step`, `sonata-one-model-reduced.step` and
   `sonata-one-model.stl` were then produced from the full export in Autodesk
   CAD software.

## Regenerating and checking

    sonata/tools/export-models.sh

rebuilds the KiCad exports (full, reduced and bare board) under `build/sonata/out/`
in about a minute, fetching the pinned upstream commit if `SONATA_PCB_DIR` does
not point at a checkout. It needs `git`, `python3`, `patch`, `kicad-cli` and
KiCad's 3D model library. It never writes to this directory. STEP exports carry
a timestamp, so a rebuilt file is not byte-identical to an earlier one.

    sonata/tools/check-models.py sonata/*.step sonata/*.stl

reports which parts each model contains, matching by position, so it also
works on files that have lost their reference designators:

    sonata-one-model-reduced.step:
      board      present
      key parts  30 of 31   missing: E3
      other      0 of 412

STEP checks need OCCT's `DRAWEXE` (Fedora: `opencascade-draw`); STL checks need
`numpy`. Neither needs a display.

    tools/render-stl.py sonata/sonata-one-model.stl

draws `sonata-one-model.png` again from the STL. That script is in the
repository's top-level [`tools/`](../tools/) and needs `numpy` and Pillow.

| Tool | Purpose |
| --- | --- |
| `tools/export-models.sh` | Rebuild the STEP models from upstream |
| `tools/altium_extract_models.py` | Extract the 3D models embedded in an Altium `.PcbDoc` |
| `tools/p12-model-transform.patch` | The P12 placement correction |
| `tools/step-bboxes.sh` | List a STEP assembly's parts with their bounding boxes |
| `tools/check-models.py` | Compare a STEP or STL with `parts.tsv` |
| `tools/make-parts-table.py` | Rebuild `parts.tsv` from a full export |

## Source

These models are derived from the Sonata One KiCad project by NewAE Technology Inc., published in [newaetech/sonata-pcb](https://github.com/newaetech/sonata-pcb) under `sonata-one/sonata_kicad_project`. Sonata is part of the [Sunburst Project](https://www.sunburst-project.org).

The files here are not upstream files. See [How the models were made](#how-the-models-were-made).

## License

The upstream Sonata One design is Copyright © NewAE Technology Inc. and licensed under the Apache License, Version 2.0. A copy of that license is in [`LICENSE-Apache-2.0`](LICENSE-Apache-2.0).

The work done here on the models (the export, corrections, selection and arrangement) is made available under [CC BY 4.0](../LICENSE). The underlying Sonata One design remains under the Apache License, Version 2.0. The scripts in `tools/` are under the [MIT License](tools/LICENSE).

The case in [`enclosure/`](enclosure/) is the repository owner's original work
under CC BY 4.0. It contains no board or component geometry; see its README.

### Third-party component models

The populated models contain 3D models of individual components. These were
embedded in the upstream Altium board file, and most were made by component
manufacturers and other third parties rather than by NewAE or this repository.
They are included with their shapes unchanged. They remain under their owners'
terms, and neither license above grants any rights in them.
`sonata-one-model.png` is a picture of the populated mesh, so it shows these
models too.

What the source model files say about themselves:

| Parts | Model | Marking in the source file |
| --- | --- | --- |
| P1, P2, P6, P7 | `SLW-108-01-T-S` | "License CC BY-ND 4.0", organisation CADENAS |
| P4 | `SLW-110-01-T-S` | "License CC BY-ND 4.0", organisation CADENAS |
| P5 | `SLW-106-01-T-S` | "License CC BY-ND 4.0", organisation CADENAS |
| PMOD0, PMOD1 | `SSW-106-02-G-D-RA` | "License CC BY-ND 4.0", organisation CADENAS |
| SW8 | `c-2425755-1-a-3d` | organisation "TE Connectivity Ltd." |
| U15 (STL only) | `SOT23-5P95_285X145L45X40` | "©2017 PCB Libraries, Inc." |
| U12 (STL only) | KiCad library model | KiCad libraries license: CC BY-SA 4.0 with KiCad's exception for designs |
| all others | | no license statement; some name an author |

Credit for the SLW and SSW socket models: they are distributed through CADENAS
PARTsolutions under [CC BY-ND 4.0](https://creativecommons.org/licenses/by-nd/4.0/).
