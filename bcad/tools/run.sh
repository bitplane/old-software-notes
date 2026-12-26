#!/bin/bash
# run.sh LIST [NAME...] - on the PC's machine: makes each drawing of the list and saves it as BDF, DXF and PCX in C:\W, picture in shots/
W=$HOME/tmp/bcad-learn; cd $W; exec 8>busy.lock; flock -n 8 || { echo busy; exit 1; }; tools/pc wake
L=$1; shift
while IFS='|' read -r n w; do n=$(echo $n); [[ $n == \#* || -z $n ]] && continue; [ $# -gt 0 ] && [[ " $* " != *" $n "* ]] && continue
  eval "a=($w)"
  timeout ${T:-170} python3 tools/bc.py Q "${a[@]}" w:.3 E E s:$n "S:c:\\w\\$n" "D:c:\\w\\$n" "X:c:\\w\\$n" || echo "$n FAILED"
  python3 -c "import sys; sys.path.insert(0,'tools'); import bc; sys.exit(0 if bc.where() else 1)" || { echo 'no arrow: the program is gone, stopping'; break; }
  ls -l c/W/${n^^}.* | awk '{printf "%s %s  ",$5,$9} END{print ""}'
done < $L
tools/pc nap; echo done
