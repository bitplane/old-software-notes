#!/bin/bash
# usage: tools/box timeout N bash d.sh ARGS...   (drive.sh with a pause after every step)
S=$HOME/work/home-design-3d/scripts5
while [ $# -gt 0 ]; do
  case $1 in
    go|click|rclick|dbl) bash $S/drive.sh $1 $2 $3; shift 3;;
    drag) bash $S/drive.sh drag $2 $3 $4 $5; shift 5;;
    key|type|shot) bash $S/drive.sh $1 "$2"; shift 2;;
    sleep) sleep $2; shift 2;;
    *) echo bad $1; exit 1;;
  esac
  sleep ${PAUSE:-1.2}
done
