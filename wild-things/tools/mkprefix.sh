#!/bin/sh
# mkprefix.sh - make a new, closed-off wine prefix in $WORK/work/wp. Run once, with the display up.
# Removes the Z: drive and the links into the real home folder, and makes C:\work for drawings.
set -e
. "$(dirname "$(readlink -f "$0")")/env.sh"
[ -e "$WINEPREFIX" ] && { echo "$WINEPREFIX exists" >&2; exit 1; }
mkdir -p "$WORK/work" "$WORK/shots"
$ISOLATE wineboot -i > "$WORK/work/wineboot.log" 2>&1
$ISOLATE wineserver -w
unlink "$WINEPREFIX/dosdevices/z:"
for d in Desktop Documents Downloads Music Pictures Videos; do
    l="$WINEPREFIX/drive_c/users/user/$d"
    [ -L "$l" ] && unlink "$l" && mkdir "$l"
done
mkdir -p "$WINEPREFIX/drive_c/work"
# The program's Help, Sewing Inst. and web buttons must not start a browser of this computer.
$ISOLATE wine reg add 'HKCU\Software\Wine\WineBrowser' /v Browsers /d "" /f > /dev/null 2>&1
$ISOLATE wine reg add 'HKCU\Software\Wine\WineBrowser' /v Mailers /d "" /f > /dev/null 2>&1
$ISOLATE wineserver -w
find "$WINEPREFIX/drive_c/users" "$WINEPREFIX/dosdevices" -maxdepth 2 -type l -printf '%p -> %l\n'
