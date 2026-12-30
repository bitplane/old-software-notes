#!/bin/bash
# r.sh WIDTH 'steps' SHOT... : run rehearsal steps, then put the shots on one sheet (m.png)
J=~/work/setra-piste; g=$1; s=$2; shift 2
timeout 500 ~/oldcad-data/tools/box bash $J/tools/d.sh "$s" 2>&1 | grep -v "X Error\|opcode\|Resource id\|erial number"
cd $J/shots; f=(); for i in "$@"; do f+=($i.png); done; [ -n "$1" ] && montage "${f[@]}" -tile 2x -geometry ${g}x+2+2 m.png
