# tools/box bash take.sh [--rec] : boot fresh and perform (log in take.log)
export WORK=~/work/3d-zeichnen-atari; cd $WORK/scripts
bash stop.sh >/dev/null 2>&1; rm -f $WORK/cues.tsv $WORK/rec.avi
BOOT=15 bash start.sh; DISPLAY=:369 xdotool mousemove 320 200
timeout 560 python3 -u perform.py "$@" >$WORK/take.log 2>&1; echo DONE $? >>$WORK/take.log
