#!/bin/bash
# voice.sh N [ID...] - the emulator machine says the lines, the recogniser here writes them down
cd ~/tmp/freecad-1-film; O="-o ClearAllForwardings=yes"; ssh $O EMU_HOST "mkdir -p ~/tmp/freecad-1-film/{plan,takes,work,final}"
scp $O -q takes.py EMU_HOST:tmp/freecad-1-film/; scp $O -q plan/script.txt EMU_HOST:tmp/freecad-1-film/plan/
ssh $O EMU_HOST "cd ~/tmp/freecad-1-film; export OMP_NUM_THREADS=6 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=VOICELIB; FIRST=${FIRST:-0} nice python3 takes.py $* 2>&1 | grep -v onnx | tail -3"
rsync -q -r -e "ssh $O" EMU_HOST:tmp/freecad-1-film/takes/ takes/; shift; ~/tmp/heavy.sh python3 pick.py $*; echo done
