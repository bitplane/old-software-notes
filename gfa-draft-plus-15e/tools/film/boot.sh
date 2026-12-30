#!/bin/bash
# boot.sh WORK TAKE [options]: fresh start of the program for a take (run in the box)
bash $1/tools/stop.sh $1; rm -f $1/st/BARROW.000 $1/st/BARROW.INF $1/st/BARROW.BAK; bash $1/tools/start.sh "$@"
