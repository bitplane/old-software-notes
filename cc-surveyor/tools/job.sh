#!/bin/bash
# job.sh NAME... - for each: starts the PC afresh with COGO and runs the script tools/draw/NAME.txt
cd ~/tmp/cc-surveyor-learn; for n in "$@"; do echo "=== $n"; ./up 'cd CC;COGO' > /dev/null; T=${T:-400} SPEED=${SPEED:-12} ./p < tools/draw/$n.txt | tee work/job-$n.log; done
