W=~/work/3d-zeichnen-atari-data; P=$(cat $W/run2/hatari.pid)
kill -CONT -- -$P 2>/dev/null; kill -- -$P 2>/dev/null; sleep 1
[ "$1" = all ] && kill $(cat $W/run2/xvfb.pid) 2>/dev/null
sleep 1
ps -eo pid,pgid,stat,args | awk -v p=$P '$2==p'
