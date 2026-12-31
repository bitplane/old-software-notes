#!/bin/bash
# extra.sh GROUP LIST: a few more drawings in a group that is made already (in tools/box, W and SHOP set)
T=$(dirname "$(readlink -f "$0")"); g=$1; l=$T/$2; M="python3 $T/mc.py -q"
$M boot wait:25 type:MCADAM wait:25 "x:Key group" type:$g,DATA wait:2 "x:YN continue^Key filename" wait:1 "x:Key filename" save:base
python3 $T/drun.py $l -t
python3 $T/post.py $g $l reopen; python3 $T/post.py $g $l dxf; bash $T/getdisk.sh $W/out $g
echo EXTRA DONE
