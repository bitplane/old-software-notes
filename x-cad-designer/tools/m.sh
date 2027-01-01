#!/bin/bash
# m.sh OUT NAME... : console crops stacked into shots/OUT.png, each labelled
W=$(cd "$(dirname "$0")" && pwd)/shots; O=$1; shift; a=()
for n in "$@"; do a+=( -label "$n" "$W/$n.png" ); done
montage "${a[@]}" -tile 1x -geometry +0+2 -pointsize 12 "$W/$O.png"
