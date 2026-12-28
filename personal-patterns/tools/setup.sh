#!/bin/bash
# setup.sh : make the private wine prefix again from nothing (not needed while the work folder is there).
# Afterwards run each installer from C:\dl\NAME and click through it (see how-to.md). Display :2530 must be up.
W=$HOME/tmp/oc-try-personal-patterns
NOTES=$HOME/tmp/oldcad-data/programs/personal-patterns/new/notes
O=$HOME/tmp/oldcad-data/programs/personal-patterns/original
[ -e "$W/wine" ] && { echo "$W/wine exists already" >&2; exit 1; }
source "$W/scripts/env.sh"
hidden_ready 2530 || exit 1
cd "$W" || exit 1
unshare --user --map-current-user --net wineboot -i
wineserver -w
rm "$WINEPREFIX/dosdevices/z:"
for p in pp4:PP4Demo del:PP4DelDemo jkt:Jktdemo chl:Chlddemo; do
  mkdir -p "$WINEPREFIX/drive_c/dl/${p%%:*}"
  cp "$O/${p#*:}.exe" "$WINEPREFIX/drive_c/dl/${p%%:*}/"
done
mkdir -p "$WINEPREFIX/drive_c/PP"
# a PostScript printer on FILE: so that printing asks for a file name
PPD=$(ls /usr/share/ghostscript/*/lib/ghostpdf.ppd | head -1)
for a in w32x86 x64; do
  mkdir -p "$WINEPREFIX/drive_c/windows/system32/spool/drivers/$a/3"
  install -m 644 "$PPD" "$WINEPREFIX/drive_c/windows/system32/spool/drivers/$a/3/psfile.ppd"
done
cp "$NOTES/tools/psfile-printer.reg" "$WINEPREFIX/drive_c/printer.reg"
unshare --user --map-current-user --net wine reg import 'C:\printer.reg'
rm "$WINEPREFIX/drive_c/printer.reg"
