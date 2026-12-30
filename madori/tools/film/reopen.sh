# restart the program, set the floor total to square metres (not filmed), then film open, end and hook
cd ${WORK:?}/scripts; export DISPLAY=:320
timeout 90 bash restart.sh 15
timeout 40 python3 -c "
from x import *
c(239,41,s=3); c(271,216,s=1); c(230,253,s=3); shot('pre')"
timeout 400 python3 take.py r2 open hook 2>&1 | tail -5
