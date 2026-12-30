# usage (inside the box): run.sh STEPFILE : unpause MAME, run the steps, pause it again
W=$HOME/work/hires-arch
P=$(cat $W/cfg/real.pid); kill -CONT $P
sleep 3; python3 -I $W/scripts/hr.py "$1"; r=$?
kill -STOP $P; exit $r
