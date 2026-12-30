#!/bin/bash
# add a pretend PostScript printer (prints to FILE:) to the prefix; Drawing Board needs a printer
source "$(dirname "$(readlink -f "$0")")/env.sh"
for a in x64 w32x86; do d="$WINEPREFIX/drive_c/windows/system32/spool/drivers/$a/3"; mkdir -p "$d"; cp "$H/laser.ppd" "$d/"; done
cp "$H/laser.reg" "$WINEPREFIX/drive_c/laser.reg"
"$SHOP/tools/sandbox" "$W" -- bash -c 'wine regedit /S "C:\\laser.reg"; wineserver -w'
grep -ac 'Printers.*Laser' "$WINEPREFIX/system.reg"
