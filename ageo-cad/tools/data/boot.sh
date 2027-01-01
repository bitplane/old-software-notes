#!/bin/bash
# boot.sh : from the workshop folder, in the box: start emulator on :475 up to the empty project
A=~/work/ageo-cad/amiga
bash $A/start.sh 475 --uae_cpu_speed=max "$@" || exit 1
python3 -B -I $A/drive.py 475 sleep:3 929,88,1 sleep:1 400,400,1 '@ageo-cad0.78b' Return sleep:12 \
  275,270,1 drag:1:376,523:420,523 182,575,1 sleep:10 500,400,1 sleep:5 shot:main
