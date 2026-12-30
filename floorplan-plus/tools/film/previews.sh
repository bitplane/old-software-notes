#!/usr/bin/env bash
# Render the four exported drawing/report formats and the PostScript sheet.
# The native preview is captured after opening the FP2 in FloorPlan Plus.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
data=$(realpath "$1")
work=$(realpath "$2")
mkdir -p "$data/reopened" "$work/preview" "$work/matplotlib"

MPLCONFIGDIR="$work/matplotlib" XDG_CACHE_HOME="$work/cache" \
    python3 "$here/verify-dxf.py" "$data/SEEDROOM.DXF" --preview "$data/reopened/DXF.png"

magick -density 170 "$data/SEEDROOM.WMF" -alpha remove -background white \
    -trim +repage -bordercolor white -border 24 "$data/reopened/WMF.png"

# The Windows printer adds an EOT before the PostScript header.
ps_preview=$(mktemp --suffix=.png)
tail -c +2 "$data/SEEDROOM.PS" | gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pnggray -r144 \
    "-sOutputFile=$ps_preview" -
magick "$ps_preview" -trim +repage -bordercolor white -border 24 "$data/reopened/PS.png"

for ext in CSV TXT; do
    report=$(tr -d '\r' < "$data/SEEDROOM.$ext")
    magick -background white -fill '#202025' -font DejaVu-Sans-Mono -pointsize 16 \
        "label:$report" -bordercolor white -border 24 "$data/reopened/$ext.png"
done
