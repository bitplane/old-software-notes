#!/usr/bin/env bash
set -euo pipefail

work=${CAMPUS_WORK:-$HOME/tmp/oc-try-campus-draft-atari}
repo=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
original=$repo/programs/campus-draft-atari/original
mcopy=$repo/shared/screening/cad-screen-3/root/usr/bin/mcopy
mkdir -p "$work"
cd "$work"
for name in c-de c-fr de-drawing-disk de-output-disk fr-disk; do
    if [[ -e "$name" ]]; then
        printf 'Choose a fresh CAMPUS_WORK directory. %s already exists.\n' "$name" >&2
        exit 1
    fi
done

mkdir c-de c-fr de-drawing-disk de-output-disk fr-disk
(cd de-drawing-disk && lha xq "$original/USER_029.LZH")
(cd de-output-disk && lha xq "$original/USER_030.LZH")
cp de-drawing-disk/{draft.prg,draft.rsc,demo.sym} c-de/
cp -r de-drawing-disk/zeichnun.gen c-de/
cp de-output-disk/{output.prg,output.rsc,screen.sys} c-de/
cp -r de-output-disk/{laser,plotter,printer} c-de/

unzip -p "$original/ZZ-Draft v1.0 (1988-04)(Human Technologies)(fr).zip" \
    > fr-disk/ZZDRAFT.ST
MTOOLS_SKIP_CHECK=1 "$mcopy" -s -i fr-disk/ZZDRAFT.ST '::*' fr-disk/
for name in DRA LISEZ.MOI OUTPUT.PRG OUTPUT.RSC OUTPUT.SET PLT SLM804.SYS SYM TRACE.SYS ZZ_DRAFT.PRG ZZ_DRAFT.RSC; do
    cp -r "fr-disk/$name" c-fr/
done
