#!/bin/bash
# sheet.sh OUT COLS NAMES...   puts shots side by side
o=$1; c=$2; shift 2; cd ~/work/dynacadd-atari/run/shots; f=(); for n in "$@"; do f+=($n.png); done
montage -label '%f' "${f[@]}" -tile ${c}x -geometry +4+4 ~/work/dynacadd-atari/run/$o.png
