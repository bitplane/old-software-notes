#!/bin/bash
# fresh.sh : New project, rectangle with defaults, view 60/0/210 (from the workshop folder, in the box)
J=${J:-$HOME/work/draw4d-pro/amiga}
python3 $J/drive.py ${D:-161} n sleep:3 135,112,1 sleep:3 drag:3:225,48:260,97 sleep:3 550,397,1 sleep:3 drag:3:610,48:600,151 sleep:3 555,299,1 BackSpace Delete Delete Delete @60 Return 555,336,1 BackSpace BackSpace BackSpace Delete Delete Delete @210 Return sleep:1 565,361,1 sleep:3
