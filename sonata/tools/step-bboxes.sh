#!/usr/bin/env bash
# step-bboxes.sh — list the top-level parts of a STEP assembly with their
# bounding boxes, as tab-separated text on stdout.
#
# Usage:
#   step-bboxes.sh FILE.step > parts.tsv
#
# Columns: name, product, xmin, ymin, zmin, xmax, ymax, zmax (file units).
# "name" is the instance name (the reference designator in a KiCad export);
# "product" is the name of the shape it refers to.
#
# Needs OCCT's Draw harness (DRAWEXE; Fedora: opencascade-draw). No display is
# needed. Tested with OCCT 7.9.3 on Fedora 44.
#
# SPDX-License-Identifier: MIT
set -euo pipefail

die() { echo "step-bboxes.sh: $*" >&2; exit 1; }

[[ $# -eq 1 ]] || die "usage: step-bboxes.sh FILE.step"
[[ -r "$1" ]] || die "cannot read $1"
command -v DRAWEXE >/dev/null || die "DRAWEXE not found (Fedora: dnf install opencascade-draw)"

step="$(realpath "$1")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

# Draw's "pload" opens plugins by unversioned name (libTKTopTest.so). Fedora
# ships only versioned files (libTKTopTest.so.7.9), and pload then fails with a
# garbled error. Give it unversioned links where they are missing.
mkdir "$tmp/lib"
for dir in /usr/lib64 /usr/lib /usr/lib/x86_64-linux-gnu /usr/lib/aarch64-linux-gnu; do
    for lib in "$dir"/libTK*.so.*; do
        [[ -e "$lib" ]] || continue
        base="${lib##*/}"
        plain="${base%%.so.*}.so"
        [[ -e "$dir/$plain" ]] || ln -sf "$lib" "$tmp/lib/$plain"
    done
done
export LD_LIBRARY_PATH="$tmp/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

# Draw also needs to find its plugin table (the file "DrawPlugin").
if [[ ! -f "${CSF_DrawPluginDefaults:-/nonexistent}/DrawPlugin" ]]; then
    for dir in /usr/share/opencascade/resources/DrawResources \
               "${CASROOT:-/nonexistent}/resources/DrawResources" \
               "${CASROOT:-/nonexistent}/src/DrawResources" \
               /usr/share/opencascade/src/DrawResources; do
        if [[ -f "$dir/DrawPlugin" ]]; then
            export CSF_DrawPluginDefaults="$dir"
            break
        fi
    done
fi
[[ -f "${CSF_DrawPluginDefaults:-/nonexistent}/DrawPlugin" ]] ||
    die "cannot find OCCT's DrawPlugin file; set CSF_DrawPluginDefaults to its directory"
export DRAWHOME="$CSF_DrawPluginDefaults"
export DRAWDEFAULT="$CSF_DrawPluginDefaults/DrawDefault"

cat > "$tmp/bboxes.tcl" <<'TCL'
pload MODELING OCAF XDE
ReadStep D $env(STEP_BBOXES_IN)
set out [open $env(STEP_BBOXES_OUT) w]
puts $out "name\tproduct\txmin\tymin\tzmin\txmax\tymax\tzmax"
foreach top [XGetFreeShapes D] {
    set kids [Children D $top]
    # A file holding one part and no assembly: report the part itself.
    if {[llength $kids] == 0} { set kids [list $top] }
    foreach k $kids {
        set name ""
        catch { set name [GetName D $k] }
        set product ""
        if {![catch {XGetReferredShape D $k} ref]} { catch { set product [GetName D $ref] } }
        XGetShape s D $k
        set bb [bounding s -optimal]
        set row [list $name $product]
        foreach v $bb { lappend row [format %.4f $v] }
        puts $out [join $row "\t"]
    }
}
close $out
exit
TCL

# Draw writes progress and warnings to stdout, so the table goes to a file.
if ! STEP_BBOXES_IN="$step" STEP_BBOXES_OUT="$tmp/out.tsv" \
        DRAWEXE -b -f "$tmp/bboxes.tcl" > "$tmp/draw.log" 2>&1 || [[ ! -s "$tmp/out.tsv" ]]; then
    tail -n 20 "$tmp/draw.log" >&2
    die "DRAWEXE could not read $1"
fi
cat "$tmp/out.tsv"
