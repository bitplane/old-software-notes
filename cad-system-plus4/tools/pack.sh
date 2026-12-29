#!/bin/bash
# copy our files (not the trial "teszt") out of data.d64 and onto a fresh disk
W=$HOME/work/cad-system-plus4; cd $W || exit 1; mkdir -p out
[ -f out/cadc4-tests.d64 ] && rm $W/out/cadc4-tests.d64
c1541 -format "cadc4 tests,01" d64 out/cadc4-tests.d64 >/dev/null 2>&1
for n in line triangle square square-open square-noend cube cube-moved numbers points-only house; do
  c1541 disk/data.d64 -read "$n,s" out/$n.seq >/dev/null 2>&1
  c1541 out/cadc4-tests.d64 -write out/$n.seq "$n,s" >/dev/null 2>&1
done
c1541 out/cadc4-tests.d64 -list 2>&1 | grep -v '^Unit\|OPENCBM\|^D64'
