#!/bin/bash
# run in the box: starts Terramodel (assembled from the installer's cabinets in C:\tm) on :145
W=$HOME/work/terramodel
bash $W/tools/x-start.sh
setsid bash $W/tools/wine-run.sh "cd $W/wineprefix/drive_c/tm2/program && wine explorer /desktop=tm,1280x930 'C:\\tm2\\program\\Terramodel.exe'; wineserver -w" >$W/tm.log 2>&1 &
echo $! > $W/tm.pid
sleep ${1:-20}
