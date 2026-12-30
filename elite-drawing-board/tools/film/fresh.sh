#!/bin/bash
# fresh.sh - stop, put the supplied catalogs back, start again, and set the window
S=~/oldcad-data; W=${W:?work folder}; O=${O:?folder with the supplied catalogs}
C="wineprefix/drive_c/users/Public/Documents/Elite Software Data/Drawing Board 6/Catalogs"
cd $S; timeout 60 tools/box $W/tools/stop.sh; sleep 3
cp -a "$O/$C/." "$W/$C/"
timeout 100 tools/box timeout 90 $W/tools/start.sh; timeout 120 tools/box timeout 110 $W/tools/win.sh
