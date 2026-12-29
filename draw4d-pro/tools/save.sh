#!/bin/bash
# save.sh NAME : Project > Save As into Results: (run from the workshop folder, in the box)
J=${J:-$HOME/work/draw4d-pro/amiga}
python3 $J/drive.py ${D:-161} drag:3:150,48:130,108 sleep:4 160,120,1 sleep:2 330,268,1 BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete "@$1" sleep:1 shot:sv 365,286,1 sleep:5 shot:sv2
