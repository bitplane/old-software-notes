#!/bin/bash
# batch.sh SPEC : draw (first session), reopen copies (second session), pictures + sheet
set -e
W=~/work/jil2d; cd $W
n=$(basename $1 .py)
for d in drive view; do mkdir -p $d; for f in $SHOP/programs/jil2d/new/setup/atari/*; do [ -f $d/$(basename $f) ] || install -m 644 $f $d/; done; [ -f $d/DONE.FIG ] && mv $d/DONE.FIG out/DONE.$d.$n.$RANDOM; done
python3 -B -I scripts/gen.py $1
bash scripts/run.sh drive
mkdir -p keep/$n
for f in $(cat out/names.txt); do for e in DWG FIG; do [ -f drive/$f.$e ] && { cp drive/$f.$e keep/$n/; cp drive/$f.$e view/; } || true; done; done
for f in drive/MY.LIB; do [ -f $f ] && cp $f view/ keep/$n/ 2>/dev/null || { [ -f $f ] && cp $f view/ && cp $f keep/$n/; }; done
bash scripts/run.sh view
python3 -I scripts/mon.py $n
