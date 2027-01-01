#!/bin/bash
T=$(dirname "$(readlink -f "$0")"); W=~/work/elite-drawing-board
export EDB_DESK=0 EDB_DIR="$W/wineprefix/drive_c/Program Files (x86)/Elite Software/Drawing Board 6"
exec "$T/run.sh" 'C:\Program Files (x86)\Elite Software\Drawing Board 6\DrawBrd.exe'
