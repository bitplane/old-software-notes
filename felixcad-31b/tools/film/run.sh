#!/bin/sh
# inside the sandbox
export WINEPREFIX=$W/wp WINEDEBUG=-all
cd $WINEPREFIX/drive_c/FELIX31/FCAD_BIN
wine 'C:\FELIX31\FCAD_BIN\felix31.exe'
wineserver -w
