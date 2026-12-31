#!/bin/bash
# batch.sh OUTNAME NAME... : make, then open each again; contact sheet shots/OUTNAME.png  (run outside the box)
W=~/work/knitwear-designer-bbc; out=$1; shift
cd "${SHOP:?set SHOP to the workshop}"
tools/box timeout 1500 python3 -B -I $W/scripts/drive.py make "$@"
tools/box timeout 1500 python3 -B -I $W/scripts/drive.py open "$@"
cd $W; F=""; for n in "$@"; do for i in 0 1 2; do p=shots/${n}_o$i.png; [ -f $p ] || p=scripts/blank.png; F="$F $p"; done; done
python3 -B -I scripts/cs.py shots/$out.png 6 0.34 $F; md5sum $(for n in "$@"; do echo made/$n.pattern; done) | sort | uniq -w32 -D
