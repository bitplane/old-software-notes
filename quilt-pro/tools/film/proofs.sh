#!/usr/bin/env bash
# Rasterize the three PostScript pages and a closer template source for the editor.
set -euo pipefail
take=$(realpath "${1:?Supply the recorded take directory}")
mkdir -p -- "${2:?Supply the proof output directory}"
output=$(realpath "$2")
stage=$(mktemp -d /tmp/quilt-pro-proofs.XXXXXX)
for item in QUILT YARDAGE TRIANGLE; do
    cp -- "$take/C/$item.PS" "$stage/$item.PS"
    gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r105 \
       -sOutputFile="$stage/$item.png" "$stage/$item.PS"
    install -m 644 -- "$stage/$item.png" "$output/$item.png"
done
gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r210 \
   -sOutputFile="$stage/triangle-210.png" "$stage/TRIANGLE.PS"
install -m 644 -- "$stage/triangle-210.png" "$output/triangle-210.png"
