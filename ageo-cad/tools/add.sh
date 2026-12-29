#!/bin/bash
# add.sh X,Y,Z ... : Add Point (Amiga+d) at world coordinates on the default 400x300 m map at 100% zoom.
# The click is at 147+X*4/3 , 135+Y*4/3; only multiples of 3 m land exactly. Z is typed in the Z-value window.
for t in "$@"; do IFS=, read X Y z <<<"$t"
  cx=$((147 + X*4/3)); cy=$((135 + Y*4/3))
  python3 "$(dirname "$0")"/drive.py ${D:-157} amiga:d sleep:0.5 $cx,$cy,1 sleep:1 $((cx+9)),545,1 sleep:0.3 amiga:x "@$z" Return sleep:0.3 $((cx-16)),235,1 sleep:0.8
done
