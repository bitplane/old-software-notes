#!/bin/bash
# batch.sh NAME... - inside the box: wake, make, copy out, freeze
cd ~/work/isoptikon; export DISPLAY=:523; bash tree.sh CONT
F=$SHOP/programs/isoptikon/new/testdata/fine; mkdir -p $F/pictures
timeout ${T:-560} python3 -B -I tools/mk.py "$@" 2>&1 | tail -8
for n in "$@"; do for e in iso emf; do [ -f box/pfx/drive_c/work/$n.$e ] && cp box/pfx/drive_c/work/$n.$e $F/; done; done
bash tree.sh STOP
