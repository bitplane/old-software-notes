#!/bin/bash
# load.sh NAME SHOT : Project > Load from Results: (answers the "Continue?" requester too)
J=${J:-$HOME/work/draw4d-pro/amiga}
python3 $J/drive.py ${D:-161} drag:3:150,48:130,78 sleep:4 135,112,1 sleep:4 shot:ld0-$2 160,120,1 sleep:2 330,268,1 BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace BackSpace Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete Delete "@$1" sleep:1 150,286,1 sleep:8 shot:$2
