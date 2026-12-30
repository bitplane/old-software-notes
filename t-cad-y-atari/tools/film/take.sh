#!/bin/bash
# tools/box bash take.sh [--rec] : boot fresh and perform (run detached; log in take.log)
export WORK=~/work/t-cad-y-atari; cd $WORK
rm -f st/WALL.TEX cues.tsv
bash scripts/boot.sh >/dev/null 2>&1
cd scripts; timeout 900 python3 -u perform.py "$@" >$WORK/take.log 2>&1; echo DONE >>$WORK/take.log
