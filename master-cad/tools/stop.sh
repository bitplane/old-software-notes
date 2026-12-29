# stop only the Hatari and Xvfb that start.sh started, by their ids
cd ~/work/master-cad
H=$(cat hatari.pid); X=$(cat xvfb.pid)
echo "hatari-shortcut quit" > hatari.fifo
for i in $(seq 20); do kill -0 $H 2>/dev/null || break; sleep 0.5; done
kill -0 $H 2>/dev/null && kill $H
kill $X; sleep 1
kill -0 $H 2>/dev/null && echo "hatari still running"; kill -0 $X 2>/dev/null && echo "Xvfb still running"
ps -eo pid,args | grep -E "oc-try-master-cad|Xvfb :124" | grep -v grep || echo stopped
