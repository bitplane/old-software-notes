#!/bin/bash
# sheet.sh NAME - on a design screen: open Print Design Sheet, close it, keep the DXF it wrote
# as $PM_WORK/dxf/NAME.dxf, and draw it to $PM_WORK/dxf/NAME.png
. "$(dirname "$0")/env.sh"
here=$(dirname "$0"); mkdir -p "$PM_WORK/dxf"
src=$PM_WORK/wine/drive_c/BoutiqueDemo/DesignFile.dxf
rm -f "$PM_WORK/wine/drive_c/BoutiqueDemo/DesignFile.dxf"
"$here/click.sh" 176 62; sleep 5
"$here/click.sh" 864 63; sleep 2
[ -f "$src" ] || { echo "no DesignFile.dxf written; take a screenshot" >&2; exit 1; }
cp "$src" "$PM_WORK/dxf/$1.dxf"
python3 -I "$here/dxfpng.py" "$PM_WORK/dxf/$1.dxf" "$PM_WORK/dxf/$1.png"
