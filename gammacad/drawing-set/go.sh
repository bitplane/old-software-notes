#!/bin/bash
# go.sh - start GammaCAD through automation on :520 (counts one use). Run in the box.
cd ~/work/gammacad; scripts/up
n=$(($(wc -l < uses.log)+1)); [ $n -le 30 ] || { echo "too many uses"; exit 1; }; echo "$n $(date -Is) data automation start" >> uses.log
W=box/pfx/drive_c/work; mkdir -p box/tmp; sed 's/$/\r/' scripts/serve.js > $W/serve.js; rm -f $W/cmd.txt $W/out.txt
WINEDEBUG=err+all setsid bash -c 'scripts/sand /opt/wine-stable/bin/wine explorer /desktop=gcad,1024x768 cscript //nologo "c:\\work\\serve.js"; :' </dev/null >wine.log 2>&1 &
echo use $n; sleep 25; scripts/shot start; scripts/mine | wc -l
