# Handoff

**Snapshot:** 2026-12-18, after pull request #1.

A point-in-time restart note. Check `git log` and the files themselves before
relying on it, and update it whenever the state below changes.

## Goal

A 3D-printable enclosure for the Sonata One development board. This repository
holds the board models that the enclosure will be designed around and the tools
behind them. **No enclosure design exists yet.**

## Done

- Four models of the board are published in `sonata/`: the bare PCB, two
  reduced versions (key parts only) and an STL of the fully populated board.
- `sonata/parts.tsv` lists all 443 modelled parts with position and size.
- `sonata/tools/` rebuilds the STEP models from the upstream KiCad project and
  checks what any model contains.
- `sonata/README.md` documents the coordinate frame, the key parts, what the
  models lack and how they were made.

Last check of the published models (`sonata/tools/check-models.py`):

| File | Board | Key parts | Other parts |
| --- | --- | --- | --- |
| `sonata-one-model-pcb.step` | present | 0 of 31 | 0 of 412 |
| `sonata-one-model-reduced.step` | present | 30 of 31, missing E3 | 0 of 412 |
| `sonata-one-model-reduced-kicad.step` | present | 31 of 31 | 0 of 412 |
| `sonata-one-model.stl` | present | 31 of 31 | 412 of 412 |

## Open, in suggested order

1. **Measure a real board.** Needs the owner and calipers. The models lack the
   parts that set an enclosure's height:
   - capacitor C5: height and diameter;
   - pin headers P8, P9 and P10: height;
   - the display: how far its top surface stands above the board (the model
     shows 2.5 mm and is probably low);
   - board thickness, and a spot check of the outline and one mounting-hole
     spacing against the models.

   Record the results in `sonata/README.md` under "What the models do not show".

2. **Decide what the enclosure is for.** Needs the owner. Do not start a design
   before these are answered:
   - open tray or closed case;
   - whether the Raspberry Pi, Arduino, PMOD and mikroBUS headers must stay
     usable with boards plugged in;
   - which of the joystick, buttons and DIP switches need access;
   - mounting on the four inner holes or the three corner holes;
   - printer bed size and material.

3. **Design the enclosure.** The approach is undecided: generate it from a
   script driven by `parts.tsv`, which needs a CAD library (none was installed
   on the machine used so far), or model it in the owner's CAD program from a
   reduced STEP. Put it under `sonata/enclosure/`.

4. **`sonata-one-model-reduced.step` lacks terminal block E3.** Re-export it
   from CAD with E3, or remove it in favour of
   `sonata-one-model-reduced-kicad.step`. Both need the owner's say-so.

5. **Report upstream.** Nothing has been filed with
   [newaetech/sonata-pcb](https://github.com/newaetech/sonata-pcb). Draft an
   issue and get the owner's go-ahead before posting. Findings:
   - header P12's 3D model is placed upside down and 7.62 mm off its pads
     (fix: `sonata/tools/p12-model-transform.patch`);
   - the KiCad project refers to `ALTIUM_EMBEDDED_MODELS/`, which is not in the
     repository;
   - U12 refers to a KiCad library model name the KiCad 10 library lacks;
   - the KiCad port is marked Apache-2.0, while the Altium project and the
     schematic PDF are marked CC-SA.

6. **Optional: stand-ins for the unmodelled parts.** Once measured, simple
   solids for C5, P8 to P10 and SW9 would make clearance checks complete.

7. **For the owner to confirm:** `sonata/tools/LICENSE` puts the scripts under
   the MIT License in the owner's name. It was added in pull request #1.

## Decisions on record

- The work done here on the models is CC BY 4.0. The upstream design stays
  Apache-2.0. Third-party component models keep their owners' terms; see the
  notice in `sonata/README.md`.
- Published model files are not replaced. The KiCad-exported reduced model was
  added beside the CAD-exported one for that reason.
- Changes to this repository are planned first for the owner to review.
  Commits and pushes happen only when asked.

## Resuming

    sonata/tools/check-models.py sonata/*.step sonata/*.stl    # confirm the table above
    sonata/tools/export-models.sh                              # rebuild the STEP models into build/sonata/out/

`export-models.sh` takes about a minute. On first run it downloads the pinned
upstream commit (about 290 MB) unless `SONATA_PCB_DIR` points at an existing
checkout. The full populated STEP is not in this repository; that script
produces it as `build/sonata/out/sonata-one-model-full.step`.

Environment last used: Fedora 44, KiCad 10.0.8, OCCT 7.9.3 (`DRAWEXE`),
Python 3 with numpy. No FreeCAD, no display. `AGENTS.md` lists the pitfalls.
