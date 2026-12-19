#!/usr/bin/env bash
# export-models.sh — rebuild the Sonata One STEP models from the upstream
# KiCad project.
#
# Usage:
#   sonata/tools/export-models.sh
#
# Everything is written under build/sonata/ at the top of this repository
# (override with BUILD_DIR). Nothing in sonata/ and nothing in an upstream
# checkout is modified. Results land in build/sonata/out/:
#
#   sonata-one-model-full.step            board with all 443 modelled parts
#   sonata-one-model-reduced-kicad.step   board with the key parts only
#   sonata-one-model-pcb-kicad.step       bare board
#   parts.tsv                             part table (when DRAWEXE is present)
#
# Environment:
#   SONATA_PCB_DIR   an existing checkout of newaetech/sonata-pcb to read from;
#                    without it the pinned commit is fetched into the build dir
#   KICAD_3DMODELS   KiCad's 3D model library (default /usr/share/kicad/3dmodels)
#   BUILD_DIR        where to work (default <repo>/build/sonata)
#
# Needs git, python3, patch and kicad-cli (tested with KiCad 10.0.8).
# The checks at the end also need OCCT's DRAWEXE; they are skipped without it.
#
# SPDX-License-Identifier: MIT
set -euo pipefail

UPSTREAM_URL=https://github.com/newaetech/sonata-pcb.git
UPSTREAM_COMMIT=13b8a6d5ed6a8840c6531ddc280e8afb6903ce11

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../.." && pwd)"
BUILD="${BUILD_DIR:-$REPO/build/sonata}"
KICAD_3DMODELS="${KICAD_3DMODELS:-/usr/share/kicad/3dmodels}"
WORK="$BUILD/work"
OUT="$BUILD/out"

die() { echo "export-models.sh: $*" >&2; exit 1; }
say() { echo "==> $*"; }

[[ "$BUILD" != / ]] || die "refusing to use / as the build directory"

for tool in git python3 patch kicad-cli; do
    command -v "$tool" >/dev/null || die "$tool not found"
done

# --- 1. Upstream sources ----------------------------------------------------
if [[ -n "${SONATA_PCB_DIR:-}" ]]; then
    SRC="$(cd "$SONATA_PCB_DIR" && pwd)"
    head="$(git -C "$SRC" rev-parse HEAD 2>/dev/null || true)"
    [[ "$head" == "$UPSTREAM_COMMIT" ]] ||
        echo "warning: $SRC is at ${head:-an unknown commit}, not the pinned $UPSTREAM_COMMIT" >&2
else
    SRC="$BUILD/sonata-pcb"
    if [[ "$(git -C "$SRC" rev-parse HEAD 2>/dev/null || true)" != "$UPSTREAM_COMMIT" ]]; then
        say "Fetching newaetech/sonata-pcb at ${UPSTREAM_COMMIT:0:8}"
        mkdir -p "$SRC"
        git -C "$SRC" init -q
        git -C "$SRC" fetch -q --depth 1 "$UPSTREAM_URL" "$UPSTREAM_COMMIT"
        git -C "$SRC" checkout -q FETCH_HEAD
    fi
fi
PCB="$SRC/sonata-one/sonata_kicad_project/SONATA-ONE.kicad_pcb"
PCBDOC="$SRC/sonata-one/sonata_altium_project/cheriot-test.PcbDoc"
[[ -f "$PCB" && -f "$PCBDOC" ]] || die "no Sonata One project under $SRC"

# --- 2. A private copy of the board, with its 3D models beside it ------------
rm -rf "$WORK" "$OUT"
mkdir -p "$WORK" "$OUT"
cp "$PCB" "$WORK/SONATA-ONE.kicad_pcb"

# The board points at ${KIPRJMOD}/ALTIUM_EMBEDDED_MODELS/<name>, a folder the
# upstream repository does not include. Recreate it from the Altium board file.
say "Extracting the embedded 3D models"
python3 "$HERE/altium_extract_models.py" "$PCBDOC" "$WORK/ALTIUM_EMBEDDED_MODELS" \
    --check "$WORK/SONATA-ONE.kicad_pcb"

# --- 3. U12's model -----------------------------------------------------------
# U12 points at a KiCad library model by a name the library does not have:
# ${KICAD8_3DMODEL_DIR}/Package_DFN_QFN.3dshapes/HVQFN-24-1EP_4x4mm_P0.5mm_EP2.5x2.5mm.wrl
# kicad-cli substitutes a .step for a .wrl only when the .wrl itself exists, so
# provide a placeholder .wrl and, under that name, the library's EP2.1x2.1mm
# model (the same 4 x 4 mm package; only the hidden exposed pad differs).
U12_DIR="$WORK/kicad8-3dmodels/Package_DFN_QFN.3dshapes"
U12_NAME=HVQFN-24-1EP_4x4mm_P0.5mm_EP2.5x2.5mm
u12_model=""
for candidate in "$U12_NAME" HVQFN-24-1EP_4x4mm_P0.5mm_EP2.1x2.1mm; do
    if [[ -f "$KICAD_3DMODELS/Package_DFN_QFN.3dshapes/$candidate.step" ]]; then
        u12_model="$KICAD_3DMODELS/Package_DFN_QFN.3dshapes/$candidate.step"
        break
    fi
done
[[ -n "$u12_model" ]] ||
    die "no HVQFN-24 model under $KICAD_3DMODELS (install KiCad's 3D model library, or set KICAD_3DMODELS)"
mkdir -p "$U12_DIR"
printf '#VRML V2.0 utf8\n' > "$U12_DIR/$U12_NAME.wrl"
ln -s "$u12_model" "$U12_DIR/$U12_NAME.step"

# --- 4. P12's placement -------------------------------------------------------
# Upstream places P12's model upside down and 7.62 mm off its pads. Give it the
# transform of its correctly placed sibling P11.
say "Correcting P12's model placement"
patch --quiet "$WORK/SONATA-ONE.kicad_pcb" < "$HERE/p12-model-transform.patch"

# --- 5. Export ----------------------------------------------------------------
export_step() {     # export_step NAME [extra kicad-cli options]
    local name="$1"; shift
    say "Exporting $name.step"
    if ! (cd "$WORK" && KICAD8_3DMODEL_DIR="$WORK/kicad8-3dmodels" \
            kicad-cli pcb export step --subst-models -f "$@" \
            -o "$OUT/$name.step" SONATA-ONE.kicad_pcb) > "$OUT/$name.log" 2>&1; then
        tail -n 20 "$OUT/$name.log" >&2
        die "kicad-cli failed for $name (log: $OUT/$name.log)"
    fi
    if grep -q -e 'Could not add 3D model' -e 'File not found' "$OUT/$name.log"; then
        grep -e 'Could not add 3D model' -e 'File not found' "$OUT/$name.log" | sort -u >&2
        die "$name is missing 3D models (log: $OUT/$name.log)"
    fi
}

key_parts="$(awk -F'\t' 'NR > 1 && $2 == "key" { printf "%s%s", sep, $1; sep = "," }' "$HERE/../parts.tsv")"
[[ -n "$key_parts" ]] || die "no key parts listed in $HERE/../parts.tsv"

export_step sonata-one-model-full
export_step sonata-one-model-reduced-kicad --component-filter "$key_parts"
export_step sonata-one-model-pcb-kicad --board-only

# --- 6. Check the results -----------------------------------------------------
if command -v DRAWEXE >/dev/null; then
    say "Checking the exports against sonata/parts.tsv"
    "$HERE/step-bboxes.sh" "$OUT/sonata-one-model-full.step" > "$OUT/bboxes-full.tsv"
    python3 "$HERE/make-parts-table.py" "$WORK/SONATA-ONE.kicad_pcb" "$OUT/bboxes-full.tsv" > "$OUT/parts.tsv"
    python3 "$HERE/check-models.py" --require all "$OUT/sonata-one-model-full.step"
    python3 "$HERE/check-models.py" --require key "$OUT/sonata-one-model-reduced-kicad.step"
else
    echo "DRAWEXE not found: skipping the checks" >&2
fi

say "Done"
(cd "$OUT" && ls -l -- *.step && sha256sum -- *.step)
