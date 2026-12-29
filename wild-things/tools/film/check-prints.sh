#!/usr/bin/env bash
# Render every printed page and prepare the reference pictures for testdata.
set -euo pipefail
take=${1:?path to the captured prints}
checks=${2:?private /tmp directory for Ghostscript}
mkdir -p "$checks"
for name in POCKET APRON STYLE; do
    cp "$take/$name.PS" "$checks/$name.ps"
    gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pnggray -r96 \
        -sOutputFile="$checks/$name-%02d.png" "$checks/$name.ps"
done
test -f "$checks/APRON-09.png"
test ! -e "$checks/APRON-10.png"
for name in POCKET STYLE; do
    test -f "$checks/$name-01.png"
    test ! -e "$checks/$name-02.png"
done
# Wine places landscape content sideways on a portrait PostScript device.
# Turn the picture of each sheet so its printed footer is along the bottom.
for page in "$checks/"*-??.png; do
    convert "$page" -rotate 90 "${page%.png}-landscape.png"
done
montage "$checks/APRON-01-landscape.png" "$checks/APRON-04-landscape.png" "$checks/APRON-07-landscape.png" \
        "$checks/APRON-02-landscape.png" "$checks/APRON-05-landscape.png" "$checks/APRON-08-landscape.png" \
        "$checks/APRON-03-landscape.png" "$checks/APRON-06-landscape.png" "$checks/APRON-09-landscape.png" \
        -tile 3x3 -geometry 528x+3+3 -background '#999999' "$take/apron-print.png"
cp "$checks/POCKET-01-landscape.png" "$take/pocket-print.png"
cp "$checks/STYLE-01-landscape.png" "$take/style-print.png"
