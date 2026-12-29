#!/usr/bin/env bash
# Run from the persistent capture shell after starting a fresh Wild Things! session.
set -euo pipefail
take="${1:?path to the captured patterns}"
ui="$WORK/tools/ui.sh"
prefix="$WORK/work/apron-wp/drive_c/WGWildThings"
trap 'chmod 644 "$prefix/Patterns.las" "$prefix/pocket.las" "$prefix/StyleSheet.dxf"' EXIT
install -m 444 "$take/APRON.LAS" "$prefix/Patterns.las"
install -m 444 "$take/POCKET.LAS" "$prefix/pocket.las"
install -m 444 "$take/STYLE.DXF" "$prefix/StyleSheet.dxf"
"$ui" click 510 223
sleep 2
"$ui" click 473 285
"$ui" click 166 103
"$ui" click 513 417
"$ui" click 638 466
"$ui" click 596 518
"$ui" shot apron-reopened
"$ui" click 150 78
"$ui" shot pocket-reopened
"$ui" click 248 78
"$ui" shot style-reopened
for image in apron-reopened pocket-reopened style-reopened; do
    cp "$WORK/shots/$image.png" "$take/$image.png"
done
"$ui" click 567 45
