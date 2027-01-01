#!/bin/bash
# verify.sh NAME[:SEP] ... - restart, open each file again, take its picture, print input and results, take the bent picture
. ~/work/cadre/s/env.sh; cd $W; tree -CONT
for a in "$@"; do n=${a%:*}; sep=3; [ "$a" != "$n" ] && sep=${a#*:}
  open.sh "C:\\work\\$n.FEM" v-$n
  m k:ctrl+i w:1 settle; pr.sh $n.txt $sep
  case $n in D[BZACTI]*) m k:alt+s w:.3 k:v w:1.2 settle k:Return w:2 settle shot:v-$n-bent; m k:ctrl+p w:1.5 settle;;
   *) m k:alt+s w:.3 k:d w:1 settle k:Return w:1.2 settle shot:v-$n-bent
      m k:ctrl+p w:1.5 settle 256,241 w:.5 329,592 w:1 settle 160,176 w:.5 202,396 w:1 settle;; esac
  R=$n-R; [ ${#R} -le 8 ] || R=${n}R; pr.sh $R.txt $sep
  shot v-$n-end
  echo "== $n $(cd pfx/drive_c/work; ls | grep -i "^$n[.-]" | tr '\n' ' ')"
done
tree -STOP
