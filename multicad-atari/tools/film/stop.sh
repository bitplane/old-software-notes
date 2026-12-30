# stop only what start.sh started
W=~/work/multicad-atari; cd $W
[ -p hatari.fifo ] && kill -0 $(cat hatari.pid) 2>/dev/null && timeout 3 sh -c 'echo "hatari-shortcut quit" > hatari.fifo'; sleep 2
kill -0 $(cat hatari.pid) 2>/dev/null && kill $(cat hatari.pid)
[ "${1:-}" = all ] && kill $(cat xvfb.pid) 2>/dev/null; sleep 1; true
