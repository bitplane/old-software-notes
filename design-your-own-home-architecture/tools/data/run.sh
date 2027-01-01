#!/bin/bash
# run.sh STEPFILE [TIMEOUT] (outside) : run a step file in the box
cp "$1" ~/work/dyoh-arch/mine/cur.q
cd $WORKSHOP; tools/box timeout $(( ${2:-200}+20 )) bash ~/work/dyoh-arch/mine/q.sh ~/work/dyoh-arch/mine/cur.q ${2:-200}
