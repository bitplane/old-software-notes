#!/bin/bash
# reopenall.sh NAME... - on the machine with the emulator: reopen.py for each, in a fresh start
cd ~/tmp/st-cad-kidron-learn; export PYTHONPATH=tools
for n in "$@"; do if [ $n = MEDIUM ]; then export MON=rgb EXTRA="--tos-res med" MEDIUM=1; else export MON=mono EXTRA=; unset MEDIUM; fi
WAIT=12 bash tools/re.sh >/dev/null; timeout 60 python3 tools/reopen.py $n; done; echo ALLDONE
