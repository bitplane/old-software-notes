#!/bin/bash
# run as: tools/box bash .../scripts/save.sh NAME [types...]   types: emd dxf wrl1 wrl2 3ds bmp jpg
# Saves the scene through File > Save..., one dialog per type, into C:\em. NAME without extension.
export DISPLAY=:${D:-118}; n=$1; shift
for t in ${@:-emd}; do
  case $t in emd) i=0;; dxf) i=1;; wrl1) i=2;; wrl2) i=3;; 3ds) i=4;; bmp) i=5;; jpg) i=6;; esac
  case $t in wrl1) f=$n-v1;; wrl2) f=$n-v2;; *) f=$n;; esac
  xdotool key alt+f; sleep .4; xdotool key s; sleep 1.2
  xdotool key alt+t; sleep .3; xdotool key Home; for k in $(seq $i); do xdotool key Down; sleep .1; done
  xdotool key alt+n; sleep .3; xdotool key ctrl+a; xdotool type --delay 60 -- "$f"; sleep .3; xdotool key Return; sleep 1.5
done
