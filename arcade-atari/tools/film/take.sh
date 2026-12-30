#!/bin/bash
# take.sh ARGS: boot fresh and perform
export WORK=~/work/arcade-atari N=331; cd $WORK/scripts
[ "$1" = --boot ] && { shift; rm -f $WORK/cues.tsv; bash boot.sh; }
timeout ${T:-1500} python3 perform.py "$@"
