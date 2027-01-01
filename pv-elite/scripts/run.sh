#!/bin/bash
# run.sh JOB.py - runs a job with pvlib's commands, emulator awake only meanwhile
W=~/work/pv-elite; cd $W
{ echo 'from pvlib import *; import traceback; awake(1); open(D+"/shots/new.txt","w").close()'; echo 'try:'; echo '    exec(open(D+"/lib.py").read())'; sed 's/^/    /' "$1"; printf '    pass\nexcept BaseException: traceback.print_exc(); shot("problem")\nfinally: awake(0)\n'; } > run/job.py
PYTHONPATH=$W timeout ${T:-580} python3 -B -u run/job.py
