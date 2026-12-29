W=~/work/introcad-data; for p in uae xvfb; do kill $(cat $W/$p.pid) 2>/dev/null; sleep 2; done; rm -f $W/pos.txt
