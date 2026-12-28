# Handoff

**Snapshot:** 2026-12-27, after the owner re-exported the base of the version
0.3 case with larger Qwiic openings (commit `90c4f3e`), supplied a STEP export
to match, and the enclosure README was rewritten to be easier to read.

A point-in-time restart note. Check `git log` and the files themselves before
relying on it, and update it whenever the state below changes.

## Goal

A 3D-printable enclosure for the Sonata One development board. This repository
holds the board models the enclosure is designed around, the tools behind them,
and the enclosure itself.

**An enclosure exists.** Version 0.3, a base and a snap-fit lid with an open
hex mesh, is in `sonata/enclosure/`. The owner designed it in CAD and has
printed it in PLA; the photo there shows it closed over a board.

## Done

- Four models of the board are published in `sonata/`: the bare PCB, two
  reduced versions (key parts only) and an STL of the fully populated board.
- `sonata/parts.tsv` lists all 443 modelled parts with position and size.
- `sonata/tools/` rebuilds the STEP models from the upstream KiCad project and
  checks what any model contains.
- `sonata/README.md` documents the coordinate frame, the key parts, what the
  models lack and how they were made.
- `sonata/enclosure/` has the case: `sonata-case-v0.3.step`, an STL each for
  the base and the lid, a photo of the print, and the earlier base-only
  `sonata-case-v0.1.stl`.
- `sonata/enclosure/README.md` documents the case. It opens with what a person
  printing the case needs (which files, assembly, what each side gives access
  to, what to know first, the version history) and names the sides left,
  right, back and front. The dimensions, every opening, the lid and the fit
  against the board models follow under "Dimensions".

Last check of the published models (`sonata/tools/check-models.py`):

| File | Board | Key parts | Other parts |
| --- | --- | --- | --- |
| `sonata-one-model-pcb.step` | present | 0 of 31 | 0 of 412 |
| `sonata-one-model-reduced.step` | present | 30 of 31, missing E3 | 0 of 412 |
| `sonata-one-model-reduced-kicad.step` | present | 31 of 31 | 0 of 412 |
| `sonata-one-model.stl` | present | 31 of 31 | 412 of 412 |
| `enclosure/sonata-case-v0.1.stl` | missing | 0 of 31 | 0 of 412 |
| `enclosure/sonata-case-v0.3-base.stl` | missing | 0 of 31 | 0 of 412 |
| `enclosure/sonata-case-v0.3-lid.stl` | missing | 0 of 31 | 0 of 412 |

The four STL rows were run again on 2026-12-27. The three board STEP rows are
from 2026-12-18; those files have not changed since. A case file is expected to
show no board and no parts. `enclosure/sonata-case-v0.3.step` has not been
through `check-models.py`, because the machine used on 2026-12-21 and
2026-12-27 had no `DRAWEXE`; the script stops with `DRAWEXE not found`. Read
from its text instead: two solids, `v0.3_base` (229 faces) and `v0.3_lid`
(404 faces), spanning the same boxes as the two version 0.3 meshes, and every
vertex of each solid (323 and 785) coincides with a vertex of its mesh. Run it
through `check-models.py` on a machine that has `DRAWEXE`.

## Open, in suggested order

1. **Case: what is still unanswered.** Needs the owner.
   - A photo of the current base, if the owner wants one. The photo in the
     README shows the first export.
   - The modelled Ethernet jack overlaps the sill of its opening by 0.5 mm.
     Intended, or to change?
   - Print settings and anything else learned from fitting the printed case,
     for the enclosure README. It records only "PLA". Its assembly steps come
     from the geometry, not from the owner: the print orientation of the lid
     and how the lid goes on are worth confirming.
   - Whether to publish the CAD source. Only exports are here, so the case
     cannot be changed from this repository.

2. **Measure a real board.** Needs the owner and calipers. The models lack the
   parts that set an enclosure's height:
   - capacitor C5: height and diameter. It has to fit under the lid, which is
     15.45 mm above the board's top face;
   - pin headers P8, P9 and P10: height;
   - the display: how far its top surface stands above the board (the model
     shows 2.5 mm and is probably low);
   - board thickness, and a spot check of the outline and one mounting-hole
     spacing against the models;
   - the rubber feet: where they are. The owner gives their height as 3 mm.

   Record the results in `sonata/README.md` under "What the models do not show".

3. **`sonata-one-model-reduced.step` lacks terminal block E3.** Re-export it
   from CAD with E3, or remove it in favour of
   `sonata-one-model-reduced-kicad.step`. Both need the owner's say-so.

4. **Report upstream.** Nothing has been filed with
   [newaetech/sonata-pcb](https://github.com/newaetech/sonata-pcb). Draft an
   issue and get the owner's go-ahead before posting. Findings:
   - header P12's 3D model is placed upside down and 7.62 mm off its pads
     (fix: `sonata/tools/p12-model-transform.patch`);
   - the KiCad project refers to `ALTIUM_EMBEDDED_MODELS/`, which is not in the
     repository;
   - U12 refers to a KiCad library model name the KiCad 10 library lacks;
   - the KiCad port is marked Apache-2.0, while the Altium project and the
     schematic PDF are marked CC-SA.

5. **Optional: a fit check for the case.** The measurements in the enclosure
   README were made with throwaway scripts: the STL meshes voxelised at 0.1 mm
   with numpy, then compared with `parts.tsv`. They were written a second time
   on 2026-12-27 to find what the new base changed. If the case keeps changing,
   turn that into a tool under `sonata/tools/` so each new export is checked
   the same way.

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
- The enclosure is a closed case for general use: a base and a snap-fit lid
  with an open hex mesh (the owner's commit `1f54390`). It is modelled in the
  owner's CAD program, not generated by a script. This settles the purpose and
  approach questions that earlier versions of this note left open.
- The case is the owner's original work under CC BY 4.0, like the rest of the
  original work here.
- Answered by the owner on 2026-12-21, after the case was compared with the
  board models: the board stands on the 3 mm rubber feet it came with, which
  is why the base has no standoffs; and the ribs inside the case walls are
  reinforcement and do not interfere with the board in the printed case. The
  enclosure README records both.
- The owner fixed the lid hook overlap on 2026-12-21 by exporting the version
  0.3 base and STEP again, in place, with a taller hook window. Checked: that
  window is the only change to the base, the lid is unchanged, and base and
  lid no longer overlap. The print in the photo predates the change.
- The owner exported the version 0.3 base again, in place, in commit `90c4f3e`
  (2026-12-27, "Adjust base so Qwiic connector fits"). Checked against the
  previous base: the two Qwiic openings are the only change (Qwiic 0 from
  7.0 × 3.9 to 8.0 × 4.9 mm, Qwiic 1 from 6.7 × 3.4 to 7.7 × 3.9 mm), 25 mm³
  of material was removed and none added, and base and lid still do not
  overlap. The enclosure README has a "Versions"
  table for these same-name exports.
- That commit left `sonata-case-v0.3.step` with the earlier Qwiic openings.
  When told, the owner supplied a new STEP export the same day (timestamp
  2026-12-27T16:46), which replaced the file in place at the owner's request.
  It was copied unchanged, so its header still carries the name it was
  exported under, `sonata-case-v0.3.step.step`. Compared with the STEP it
  replaced: the lid solid is identical and the base differs only at the two
  Qwiic openings.
- Answered by the owner on 2026-12-27, when asked whether the current base
  had been printed: "all have been printed". The enclosure README records
  that the current base has been printed. The owner did not say how it fitted,
  and the README's assembly steps are still unconfirmed (open item 1).
- Photos are published without metadata. The owner asked for the EXIF data to
  be removed from the first one; `AGENTS.md` now has that as a rule.

## Resuming

    sonata/tools/check-models.py sonata/*.step sonata/*.stl    # confirm the table above
    sonata/tools/check-models.py sonata/enclosure/*.step sonata/enclosure/*.stl
    sonata/tools/export-models.sh                              # rebuild the STEP models into build/sonata/out/

`export-models.sh` takes about a minute. On first run it downloads the pinned
upstream commit (about 290 MB) unless `SONATA_PCB_DIR` points at an existing
checkout. The full populated STEP is not in this repository; that script
produces it as `build/sonata/out/sonata-one-model-full.step`.

Environment for the model work: Fedora 44, KiCad 10.0.8, OCCT 7.9.3
(`DRAWEXE`), Python 3 with numpy. No FreeCAD, no display. `AGENTS.md` lists the
pitfalls. The 2026-12-21 and 2026-12-27 updates were made on macOS with Python 3
and numpy only. That machine has no `DRAWEXE`, and its KiCad was not used, so
nothing was exported and no STEP file went through `check-models.py`.
