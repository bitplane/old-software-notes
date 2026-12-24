#!/bin/bash
# plotjob.sh SCRIPT - starts PLOT afresh and runs tools/draw/SCRIPT.txt
cd ~/tmp/cc-surveyor-learn; ./up 'cd CC;PLOT' >/dev/null; (echo "import os; os.environ['NAMES']='$NAMES'"; cat tools/draw/$1.txt) | T=${T:-900} SPEED=12 ./p
