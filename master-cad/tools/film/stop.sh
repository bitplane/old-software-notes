cd ~/work/master-cad; H=$(cat hatari.pid)
timeout 2 bash -c 'echo "hatari-shortcut quit" > hatari.fifo'
for i in $(seq 40); do kill -0 $H 2>/dev/null || break; sleep .25; done
kill -0 $H 2>/dev/null && pkill -P $H; sleep 1; kill -0 $H 2>/dev/null && echo still; true
