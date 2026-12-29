#!/bin/bash
# start.sh [file]: end any running copy, start TigerCad in a 1024x768 Wine desktop, pause at end
. ${W:-$HOME/work/tigercad}/tools/lib.sh
cont; run stop 'wineserver -k; wineserver -w; echo ok'; for i in $(seq 40); do sleep 0.5; grep -q ok $W/cmd/stop.log 2>/dev/null && break; done; sleep 1
mkdir -p "$W/wp/drive_c/draw"
run tc "cd \"\$WINEPREFIX/drive_c/draw\" && exec wine explorer /desktop=cad,1024x768 'C:\\Program Files (x86)\\TigerCad\\tigercad.exe' $1"
sleep ${2:-9}; import -window root $W/shots/start.png; pause
