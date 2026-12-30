#!/bin/bash
# x.sh 'python lines with s'  - run steps in the live session
export WORK=~/work/arcade-atari N=331; cd $WORK/scripts; timeout ${T:-500} python3 -c "
import sys,time
from st import *
s=Arcade(); t=time.time(); v=s.v
$1
s.q(); s.pos(); print('vbl',s.v,'pos',s.p,'speed %.2f'%((s.v-v)/HZ/max(.01,time.time()-t)))"
