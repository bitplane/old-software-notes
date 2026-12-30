#!/bin/bash
# take.sh WORK NAME [film.py options] - (in the box) one take from a fresh emulator: NAME.avi, NAME-marks.json, NAME.log
W=$1; T=$2; shift 2
H=$(cd "$(dirname "$0")" && pwd)
(cd "$W" && rm -f position hd/DRAWINGS/SMOKE.DBD)
timeout 80 bash $H/start.sh $W 307 $W/$T.avi >/dev/null
timeout 4500 python3 -W ignore $H/film.py $W $W/$T "$@" > $W/$T.log 2>&1
echo "exit $?" >> $W/$T.log
[ -f $W/hd/DRAWINGS/SMOKE.DBD ] && cp $W/hd/DRAWINGS/SMOKE.DBD $W/$T.DBD
bash $H/stop.sh $W
