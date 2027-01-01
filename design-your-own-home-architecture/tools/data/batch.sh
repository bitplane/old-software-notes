#!/bin/bash
# batch.sh NAME... (outside): draw and save them, quit MAME (writes the disk), take the files out, boot again
W=~/work/dyoh-arch
python3 -I -B $W/mine/gen.py "$@" > $W/steps/batch.q
$W/run.sh $W/steps/batch.q 400 | tail -4
cd $WORKSHOP; tools/box timeout 60 bash ~/work/dyoh-arch/mine/dn.sh >/dev/null 2>&1
python3 -I -B $W/mine/prodos.py $W/run/arch.2mg $W/out/disk | grep -E 'free='
ls $W/out/disk | grep -c C5C000
A="$*"; cd $W/shots; L=(); for n in $A; do [ -f $n.png ] && L+=($n.png); done; montage -label %f -tile 3x -geometry 704x231+1+1 "${L[@]}" /tmp/claude-1000/s/338928634546/scratchpad/sheet.png
for n in $A; do [ -f $W/out/disk/$n#C5C000 ] || echo MISSING $n; done
cd $WORKSHOP; [ -n "$NOBOOT" ] || tools/box timeout 280 bash ~/work/dyoh-arch/mine/start.sh | tail -1
