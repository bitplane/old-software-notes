#!/bin/bash
# stop.sh - ends the Wine session, the window manager and the display, by their ids
cd ~/tmp/megacad-learn; [ -p box/cmd ] && timeout 5 bash -c "echo quit > box/cmd"; sleep 3
for p in box wm xvfb; do [ -f $p.pid ] && kill $(cat $p.pid) 2>/dev/null; : > $p.pid; done
sleep 1; pgrep -u "$USER" -a -f megacad-learn; echo "stopped"
