# Stops the Hatari and Xvfb that start.sh started (by their ids), nothing else.
W=${W:-$HOME/work/gfa-draft-plus-15e}
[ -p $W/hatari.fifo ] && python3 $W/scripts/drive.py $W :123 ctl 'hatari-shortcut quit'
sleep 3
kill "$(cat $W/xvfb.pid)" 2>/dev/null
sleep 1
ps -eo pid,args | grep -E "hatari .*$(basename $W)/|Xvfb :123" | grep -v -E 'grep|bwrap' | cut -c1-90 || true
