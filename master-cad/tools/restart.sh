# quit Hatari (only ours, via its own FIFO) and start the program again
cd ~/work/master-cad
P=$(cat hatari.pid)
echo "hatari-shortcut quit" > hatari.fifo
for i in $(seq 30); do kill -0 $P 2>/dev/null || break; sleep 0.5; done
kill -0 $P 2>/dev/null && kill $P
sleep 1; bash scripts/start.sh; sleep 45
