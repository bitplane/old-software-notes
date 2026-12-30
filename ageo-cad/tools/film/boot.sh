#!/bin/bash
# boot.sh : emulator up and program started to the empty project (generous waits: the machine is busy)
D=${1:-311}; A=$(cd "$(dirname "$0")/.." && pwd)/amiga
bash $A/start.sh $D
P="python3 $A/drive.py $D"
$P sleep:15 929,88,1 sleep:4 400,400,1 sleep:2 '@ageo-cad0.78b' Return sleep:30 \
  275,270,1 sleep:3 drag:1:376,523:420,523 sleep:3 182,575,1 sleep:30 500,400,1 sleep:20 900,700 sleep:2 shot:main
