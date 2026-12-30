# film.sh [1]   one session from power on; with 1 it is recorded
W=~/work/cpc-model-universe; bash $W/mame/start.sh; sleep 7; rm -f $W/marks.txt
[ -n "$1" ] && bash $W/mame/m.sh 'FILM=true'; bash $W/x.sh take.lua '' 2400; cat $W/mame/mame.log | tail -3
