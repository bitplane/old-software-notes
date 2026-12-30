#!/bin/bash
# mont.sh OUT names... : shots side by side
cd ~/work/drafix-atari/shots; o=$1; shift; montage $(printf '%s.png ' "$@") -tile 3x -geometry +3+3 -background '#888' $o.png
