#!/bin/bash
# make the private prefix. It is made inside the sandbox, whose HOME is in the work folder, so its
# folder links point there and never at a real home. Shows where they point.
source "$(dirname "$(readlink -f "$0")")/env.sh"
mkdir -p "$WINEPREFIX"
"$SHOP/tools/sandbox" "$W" -- bash -c 'wineboot -i; wineserver -w'
find "$WINEPREFIX/drive_c/users" -type l -printf '%p -> %l\n'
ls -l "$WINEPREFIX/dosdevices"
