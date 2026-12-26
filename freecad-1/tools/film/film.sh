#!/bin/bash
# film.sh NAME - build the timeline, cut the film on the emulator machine, check it, and fetch it with its stills
cd ~/tmp/freecad-1-film; O="-o ClearAllForwardings=yes"; python3 plan.py | tail -2; scp $O -q cut.py stills.py flash.py timeline.json EMU_HOST:tmp/freecad-1-film/; scp $O -q work/takes.json EMU_HOST:tmp/freecad-1-film/work/; rsync -q -r -e "ssh $O" takes/ EMU_HOST:tmp/freecad-1-film/takes/
ssh $O EMU_HOST "cd ~/tmp/freecad-1-film; nice python3 cut.py final/$1.mp4 && nice python3 flash.py final/$1.mp4 5 && nice python3 stills.py final/$1.mp4"
rsync -q -r -e "ssh $O" EMU_HOST:tmp/freecad-1-film/final/ final/
