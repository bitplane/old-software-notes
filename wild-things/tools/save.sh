#!/bin/sh
# save.sh NAME - open the Print screen for what is chosen now, copy out the files it writes, close it.
T=$(dirname "$(readlink -f "$0")")
W=${WORK:-$HOME/tmp/oc-try-wild-things}; P=$W/work/wp/drive_c/WGWildThings; D=$W/saved/all; mkdir -p $D
n=$1; ref=$D/.ref; touch $ref; sleep 1
$T/ui.sh click 170 103; sleep 2; $T/ui.sh click 596 518; sleep 4; $T/ui.sh shot pr-$n >/dev/null
for f in Patterns.las StyleSheet.dxf pocket.las; do
  if [ "$P/$f" -nt "$ref" ]; then case $f in Patterns.las) cp $P/$f $D/$n.LAS;; StyleSheet.dxf) cp $P/$f $D/$n-STYLE.DXF;; pocket.las) cp $P/$f $D/$n-POCKET.LAS;; esac
  elif [ $f != pocket.las ]; then echo "$n: $f NOT written"; fi
done
$T/ui.sh click 567 45; sleep 1.5
