#!/bin/bash
# cutall.sh - on the emulator machine: finds the waits (if the recordings are newer), works out the film and puts it together, final/film.mp4; cut.log tells how it goes
cd ~/tmp/maxoncad-film; mkdir -p final; { [ "$IDLE" ] && nice python3 idle.py $NAMES | cut -c1-90; python3 timeline.py && [ -z "$PLAN" ] && nice python3 cut.py final/film.mp4; echo FINISHED; } > cut.log 2>&1
