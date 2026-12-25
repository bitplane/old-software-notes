#!/bin/bash
# run.sh ARGS... - sends the scripts and starts rec.py on the emulator machine in the background; rec.log there tells how it goes
cd ~/tmp/maxoncad-film; S="ssh -o ClearAllForwardings=yes -o ControlPath=$HOME/tmp/maxoncad-learn/work/ssh.sock"; $S $EMU_HOST 'mkdir -p ~/tmp/maxoncad-film'; rsync -q -e "$S" rec.py $EMU_HOST:tmp/maxoncad-film/; rsync -q -e "$S" ring.py ~/tmp/maxoncad-learn/icad.py ~/tmp/maxoncad-learn/amiga.py $EMU_HOST:tmp/maxoncad-learn/
$S $EMU_HOST "cd ~/tmp/maxoncad-learn; . ./env.sh; cd ~/tmp/maxoncad-film; nohup python3 -u rec.py $* > rec.log 2>&1 </dev/null & echo started"
