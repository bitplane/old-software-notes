#!/bin/bash
# run.sh [DISPLAY] : start the emulator and AGeo-CAD up to the empty project. From the workshop folder:
#   tools/box timeout 150 bash programs/ageo-cad/new/notes/tools/run.sh 157
# Stop with: tools/box timeout 30 bash ~/work/ageo-cad/amiga/stop.sh
D=${1:-157}; A=$HOME/work/ageo-cad/amiga
bash $A/start.sh $D || exit 1
# Workbench depth gadget, Shell, start program, choose PAL 640x512 Interlaced, 16 colours, click splash away
python3 $A/drive.py $D sleep:3 929,88,1 sleep:1 400,400,1 '@ageo-cad0.78b' Return sleep:12 \
  275,270,1 drag:1:376,523:420,523 182,575,1 sleep:12 500,400,1 sleep:5 shot:main
