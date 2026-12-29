#!/bin/bash
# run as: tools/box bash .../scripts/load.sh FILE   (in C:\em; type chosen from the extension: emd dxf wrl 3ds)
# File > Load... imports the non-.emd types into the scene that is there, so use File > New first.
export DISPLAY=:${D:-118}; f=$1
case $f in *.emd) i=0;; *.dxf) i=1;; *.wrl) i=2;; *.3ds) i=3;; esac
xdotool key alt+f; sleep .4; xdotool key l; sleep 1.2
xdotool key alt+t; sleep .3; xdotool key Home; for k in $(seq $i); do xdotool key Down; sleep .1; done
xdotool key alt+n; sleep .3; xdotool key ctrl+a; xdotool type --delay 60 -- "$f"; sleep .3; xdotool key Return; sleep 2.5
