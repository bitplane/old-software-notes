#!/bin/bash
# copies our surveys, plot files and pictures from EMU_HOST
cd ~/tmp/cc-surveyor-learn; S="ssh -o ClearAllForwardings=yes"; B=EMU_HOST:tmp/cc-surveyor-learn; mkdir -p got/s got/plf got/pics
timeout 60 rsync -rtq -e "$S" $B/c/S/ got/s/; timeout 60 rsync -rtq -e "$S" --include='*.PLF' --exclude='*' $B/c/CC/ got/plf/; timeout 60 rsync -rtq -e "$S" $B/pics/ got/pics/
