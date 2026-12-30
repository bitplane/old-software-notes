#!/bin/bash
# tools/box bash x.sh 'python steps' : run steps in the live session, s = ST()
: "${WORK:?set WORK to the scratch folder}"; export WORK; cd $WORK/scripts; timeout ${T:-100} python3 -c "
import sys,time
from st import *
s=ST(); v=s.q()
exec(sys.argv[1])
s.q(); s.pos(); print('vbl',s.v,'took',round((s.v-v)/HZ,1),'pos',s.p)" "$@"
