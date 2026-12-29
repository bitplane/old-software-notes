# usage: d.sh STEP... (see drive.py). Wakes MAME, drives it, pauses it again.
W=$HOME/work/dyoh-land
m=$(cat $W/cfg/mame.pid)
trap 'kill -STOP $m' EXIT
kill -CONT $m
python3 -I $W/scripts/drive.py "$@"
