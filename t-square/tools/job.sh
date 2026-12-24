#!/bin/bash
# job.sh NAME... - runs the drawing scripts tools/draw/NAME.txt one after the other
cd ~/tmp/t-square-learn; for n in "$@"; do echo "=== $n"; SPEED=${SPEED:-10} T=1500 COLS=4 ./pp < tools/draw/$n.txt; cp work/v.png work/v-$n.png; done; ./fetch.sh
