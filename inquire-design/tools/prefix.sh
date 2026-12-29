#!/bin/bash
# make the prefix: no Z: drive, no links into a home folder
cd ~/work/inquire-design
T=${SHOP:?set SHOP to the workshop folder}/tools/sandbox
. scripts/env.sh
$T --display 121 ~/work/inquire-design -- sh -c 'wineboot -i; wineserver -w'
rm -f wineprefix/dosdevices/z:
find wineprefix/drive_c/users -type l | while IFS= read -r l; do rm -- "$l"; mkdir -- "$l"; done
ls -l wineprefix/dosdevices; find wineprefix/drive_c/users -maxdepth 2
