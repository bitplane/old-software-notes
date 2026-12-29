#!/bin/bash
# Quit the emulator and stop the Xvfb that start.sh started.  tools/box bash programs/multicad-atari/new/notes/tools/stop.sh
HERE=$(dirname "$(readlink -f "$0")"); W=${W:-$HOME/work/multicad-atari}
python3 -I "$HERE/drive.py" "$W" :${D:-125} ctl 'hatari-shortcut quit'; sleep 3
kill -0 $(cat "$W/hatari.pid") 2>/dev/null && kill $(cat "$W/hatari.pid") && sleep 1
kill $(cat "$W/xvfb.pid") 2>/dev/null; sleep 1
for p in hatari xvfb; do kill -0 $(cat "$W/$p.pid") 2>/dev/null && echo "$p still running" || echo "$p stopped"; done
