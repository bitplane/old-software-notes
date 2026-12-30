# go.sh rehearse|record [FROM TO] : fresh emulator, then the whole film
B=$(dirname $(dirname $(readlink -f $0))); export DISPLAY=:305
bash $B/tools/stop.sh; sleep 1; rm -f ${FILM_WORK:?set it to the work folder}/run/take.avi ${FILM_WORK:?set it to the work folder}/c/STOOL.3D2
if [ $1 = record ]; then bash $B/tools/start.sh color take; else bash $B/tools/start.sh color; fi
python3 $B/tools/ready.py || exit 1
python3 -I $B/tools/run.py "$@"
