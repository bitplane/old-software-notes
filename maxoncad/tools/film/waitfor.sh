#!/bin/bash
# waitfor.sh [SECONDS] - waits until rec.py has ended, or the time is up, and shows its log
S="ssh -o ClearAllForwardings=yes -o ControlPath=$HOME/tmp/maxoncad-learn/work/ssh.sock"
$S $EMU_HOST "cd ~/tmp/maxoncad-film; t=0; while [ \$t -lt ${1:-170} ] && ! grep -q -E 'all done|PROBLEM|Error' rec.log; do sleep 3; t=\$((t+3)); done; cat rec.log"
