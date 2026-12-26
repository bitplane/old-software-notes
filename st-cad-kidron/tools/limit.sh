#!/bin/bash
# limit.sh - on the machine with the emulator: loads drawings with so many records, each in a fresh start
cd ~/tmp/st-cad-kidron-learn; export PYTHONPATH=tools
for n in "$@"; do WAIT=12 bash tools/re.sh > /dev/null
timeout 90 python3 -c "from st import *; start(); move(20,390); load('$n'); time.sleep(${T:-14}); cmd('memory',.6); shot('m-$n')"; echo $n; done; echo ALLDONE
