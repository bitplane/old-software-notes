#!/bin/bash
# load.sh NAME : Project > Load (Amiga+l) of Results:NAME.  D=display (default 157)
python3 "$(dirname "$0")"/drive.py ${D:-157} amiga:l sleep:2 347,230,1 amiga:x '@Results:' Return 347,256,1 amiga:x "@$1" 136,283,1 sleep:3 shot:loaded
