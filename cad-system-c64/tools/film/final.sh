# inside the box: the whole take from a fresh start, the edit, the picture (OLDCAD = the workshop's folder)
W=$(cd "$(dirname "$0")/.." && pwd); cd "$W" || exit 1
T=900 bash scripts/run.sh take.py 0 && python3 -I scripts/edit.py && timeout 1500 nice -n 10 python3 -I scripts/render.py "$W/raw/cut.pkl" "$W/cad-system-c64.mp4" && echo ALLDONE
