#!/bin/bash
# restart.sh: stop my own program and start it again (display 198)
W=$HOME/tmp/oc-learn-madori
bash $W/scripts/stop.sh
for i in 1 2 3 4 5 6 7 8; do ps -eo args | grep -v grep | grep -q "tools/sandbox --display 198" || break; sleep 1; done
bash $W/scripts/start11.sh ${1:-10} start >/dev/null
