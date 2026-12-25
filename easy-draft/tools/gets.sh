#!/bin/bash
# fetches the drawings that the program saved into got/ED
rsync -a -e "ssh -o ClearAllForwardings=yes" --include='DW*' --include='DRAW.DAT' --include='OBJ*' --include='TX*' --exclude='*' EMU_HOST:tmp/easy-draft-learn/c/${1:-T}/ got/${1:-T}/
