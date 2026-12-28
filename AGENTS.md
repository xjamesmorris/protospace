# Agent notes for protospace

A public repository of 3D models for hardware prototyping, plus the scripts
that produce and check them. Each top-level directory covers one piece of
hardware and has its own README. At present there are two: `sonata/`, and
`rf/`, whose one model and its README are in `rf/waveguide/`.

**Start with [`HANDOFF.md`](HANDOFF.md).** It has the current state, the open
items in order, and which of them need the owner's input. Update it whenever
your work changes that state.

## Rules

- **Model files are exported artefacts.** Never edit a `.step` or `.stl` by
  hand or with text tools. To change one, change the recipe in that
  directory's `tools/` and re-export, or ask the owner to re-export it from
  CAD.
- **Do not replace, rename or delete a published model** unless asked. Add a
  new file beside it instead, and say in the README how the two differ.
- **`build/` is scratch.** Scripts write there. Never commit it.
- **Commit only when asked. Never push or open a pull request unless asked.**
  The repository is public.
- **Record provenance and terms.** Every directory README says where its
  models came from, what was changed, and under which licenses. Before adding
  a model that contains third-party component models, read the markings in the
  source files (the author and organisation fields of a STEP header) and list
  them. Never state a license over material that is not the owner's to
  license.
- **Check, then report what the check printed.** After changing a model or a
  tool, run the directory's check script and quote its output. Do not describe
  a model's contents from its file name or README.
- **Every STL has a PNG preview beside it**, with the same name.
  `tools/render-stl.py FILE.stl` draws it. Draw it again whenever the STL
  changes, add one with each new STL, and give the model a row in the contents
  table of the top-level README, under the row for its directory. That table
  is HTML, indented one column per directory level: copy a row from the same
  level, and keep the table free of blank lines. Look at the picture before
  committing it.
- Check a file's size before adding it. GitHub rejects files over 100 MB.
- **Remove metadata from photos before adding them.** Strip EXIF and XMP
  (device, time, location) without re-encoding the image, and confirm that
  none is left.

## Previews

    tools/render-stl.py sonata/sonata-one-model.stl sonata/enclosure/*.stl
    tools/render-stl.py --el 58 rf/waveguide/wg-gauge-wr19-wr-51.stl

These are the views the published previews use: the default (camera 30° to
the left of the front, 38° up) for the board and the case, and a higher
camera for the flat gauge so its numbers can be read. The script needs numpy
and Pillow, no display and no 3D library. It draws a binary STL in the
colours stored in the file, which is why the board is in colour and the case
files are grey. It is under the GPL, version 3 (`tools/LICENSE`); the scripts
in `sonata/tools/` are under the MIT License.

## Sonata

Read `sonata/README.md` first: it has the coordinate frame, the key-parts
table, what the models lack, and how they were made.

    sonata/tools/export-models.sh                              # rebuild STEP models into build/sonata/out/
    sonata/tools/check-models.py sonata/*.step sonata/*.stl    # which parts each model contains
    sonata/tools/step-bboxes.sh FILE.step                      # parts and bounding boxes, as TSV

Things worth knowing before working on it:

- Models are in millimetres in KiCad's export frame, not board coordinates.
  The README gives the conversion.
- `sonata/parts.tsv` is the reference for what is where. A KiCad export names
  parts by reference designator; other CAD programs rename them, so identify
  parts by position with `check-models.py`, not by name.
- STEP exports carry a timestamp. Compare models with `check-models.py`, not
  with checksums.
- The enclosure-relevant gaps (capacitor C5, headers P8 to P10, the display's
  real height) are listed in the README. Do not treat the model as complete.
- `sonata/enclosure/` holds the owner's case design, exported from CAD. It has
  its own README. No recipe in `tools/` produces those files, so they cannot be
  regenerated or changed here. Changes arrive as exports from the owner; do not
  replace one yourself.
- The case files use their own coordinate frame; the enclosure README gives the
  conversion. `check-models.py` reports `board MISSING` for a case file, which
  is the correct result.

## Tools on a headless Linux machine

Verified on Fedora 44 with KiCad 10.0.8 and OCCT 7.9.3. None of this needs a
display or FreeCAD.

- `kicad-cli pcb export step --subst-models` replaces a `.wrl` reference with a
  `.step` of the same name only if the `.wrl` file itself exists. Fedora's
  `kicad-packages3d` ships `.step` files only. `export-models.sh` shows the
  workaround (a placeholder `.wrl`).
- `kicad-cli pcb render` writes PNG views of a board. Pass rotation as a
  separate argument, `--rotate "-50,0,25"`; the `--rotate=...` form is
  rejected.
- OCCT's `DRAWEXE` reads STEP files and reports geometry, but as packaged on
  Fedora its `pload` command fails. Use `sonata/tools/step-bboxes.sh`, which
  sets it up, or copy its approach.
- A board file's missing-model warnings (`Could not add 3D model`,
  `File not found`) go to the export log, and the export still succeeds. Always
  read the log.
