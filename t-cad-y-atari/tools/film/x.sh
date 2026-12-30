#!/bin/bash
# tools/box bash x.sh FILE.py : run steps in the live session, s = ST()
export WORK=~/work/t-cad-y-atari; cd $WORK/scripts; timeout ${T:-100} python3 -c "
import sys,time
from st import *
s=ST(); v=s.q()
exec(open(sys.argv[1]).read())
s.q(); s.pos(); print('vbl',s.v,'took',(s.v-v)/HZ,'pos',s.p)" "$@"
