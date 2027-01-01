#!/bin/bash
# finish.sh (outside): MAME freshly booted; open every drawing on the work disk again, copy the good ones to fine/,
# then delete them from the work disk (its root directory holds only 51 entries) and boot again
W=~/work/dyoh-arch; P=$WORKSHOP/programs/design-your-own-home-architecture/new/testdata/fine
python3 -I -B $W/mine/reopen.py > $W/steps/reo.q
$W/run.sh $W/steps/reo.q 500 | tail -2
R=$(python3 -I -B $W/mine/check.py); echo "$R"
cd $W/shots; L=(); for f in $(cd $W/out/disk; ls *#C5C000 | cut -d# -f1); do L+=(re_$f.png); done; montage -label %f -tile 4x -geometry 528x173+1+1 "${L[@]}" /tmp/claude-1000/s/338928634546/scratchpad/re.png
mkdir -p $P/pictures; cp $W/fine/*#C5C000 $P/; cp $W/fine/pictures/*.png $P/pictures/
case "$R" in *"bad []"*) ;; *) echo NOT FREEING; exit 1;; esac
cd $WORKSHOP; tools/box timeout 60 bash ~/work/dyoh-arch/mine/dn.sh >/dev/null 2>&1
python3 -I -B $W/mine/free.py $W/run/arch.2mg $(cd $W/out/disk; ls *#C5C000 | cut -d# -f1) | grep -c deleted
rm -r $W/out/disk; tools/box timeout 280 bash ~/work/dyoh-arch/mine/start.sh | tail -1
ls $W/fine | grep -c C5C000
