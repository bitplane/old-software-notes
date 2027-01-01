#!/bin/bash
# (in the box) end the session and start a new one, past the title; leaves it frozen
cd ~/work/megacad/fine; python3 -B -I ctl.py cont; python3 -B -I ctl.py kill; sleep 2; bash run.sh "${1:-Wmega.Exe}" ${2:-10}
