#!/bin/bash
# copies our drawings, exports, symbols and pictures from $EMU_HOST
cd ~/tmp/t-square-learn; S="ssh -o ClearAllForwardings=yes"; B=$EMU_HOST:tmp/t-square-learn; mkdir -p got/plain got/plots got/pics got/seg
rsync -rq -e "$S" $B/c/TSQUARE/USERS/OURS/ got/ours/; rsync -rq -e "$S" $B/c/TSQUARE/PLOTS/ got/plots/; rsync -rq -e "$S" $B/pics/ got/pics/; rsync -rq -e "$S" $B/c/TSQUARE/SEGMENTS/ got/seg/
