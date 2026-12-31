#!/bin/bash
# prod.sh GROUP LIST: (in tools/box, W, SHOP set) fresh disk, make and file every drawing in LIST, open each again after a restart, export DXF and CML
T=$(dirname "$(readlink -f "$0")"); g=$1; l=$T/$2; M="python3 $T/mc.py -q"
$M quit 2>/dev/null; sleep 1; rm -f $W/hd/c.qcow2 $W/hd/a.qcow2
qemu-img convert -O qcow2 $T/../hd/c.img $W/hd/c.qcow2; qemu-img convert -O qcow2 $T/../hd/a.img $W/hd/a.qcow2
$M boot wait:25 type:MCADAM wait:25 "x:Key group" type:$g,DATA wait:2 yn "x:YN continue^Key filename" yn wait:1 "x:Key filename" save:base
python3 $T/drun.py $l -t
[ "$3" = only ] || { python3 $T/post.py $g $l reopen; python3 $T/post.py $g $l dxf; bash $T/getdisk.sh $W/out $g; }
echo PROD DONE
