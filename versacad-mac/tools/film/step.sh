#!/bin/bash
# Inside the box: step.sh FILE.py : run a python step with mac.py, under a timeout.
export WORK=~/work/versacad-mac; cd $WORK; export PYTHONPATH=$WORK; export PYTHONDONTWRITEBYTECODE=1
timeout ${T:-90} python3 "$@"
