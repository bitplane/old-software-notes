W=$(cd "$(dirname "$0")/.." && pwd)
bash $W/amiga/stop.sh; LABEL=Draw4D-Pro bash $W/amiga/start.sh 321
sleep 10
python3 $W/amiga/d2.py 321 '@stack 40000' Return '@Draw4D-Pro:Draw4D-Pro' Return sleep:45 shot:a
