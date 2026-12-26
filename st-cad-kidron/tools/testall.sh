#!/bin/bash
# testall.sh PART... - on the machine with the emulator: a fresh start and testdata.py for each part
cd ~/tmp/st-cad-kidron-learn; export PYTHONPATH=tools
for p in "$@"; do if [ $p = M ]; then export MON=rgb EXTRA="--tos-res med"; else export MON=mono EXTRA=; unset MEDIUM; fi
WAIT=12 bash tools/re.sh >/dev/null; [ $p = M ] && export MEDIUM=1
timeout 400 python3 tools/testdata.py $p; done; echo ALLDONE
