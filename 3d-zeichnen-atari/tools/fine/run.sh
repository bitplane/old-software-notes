# run.sh SECONDS STEP.py args: resume our Hatari, run the step, pause again
W=~/work/3d-zeichnen-atari-data; P=$(cat $W/run2/hatari.pid); T=$1; shift
trap 'kill -STOP -- -$P' EXIT
kill -CONT -- -$P
timeout $T python3 -I $W/s2/"$@"
