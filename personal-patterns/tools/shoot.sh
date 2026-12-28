#!/bin/bash
# shoot.sh NAME : restart the Deluxe demo, load testdata NAME.mes, picture the main window and four boxes
cd "$(dirname "$0")"
W=$HOME/tmp/oc-try-personal-patterns
T=$HOME/tmp/oldcad-data/programs/personal-patterns/new/testdata
mkdir -p "$W/wine/drive_c/TD" "$W/e1/s"
cp "$T/$1.mes" "$W/wine/drive_c/TD/$1.mes"
sh restart.sh >/dev/null || exit 1
python3 pp.py click 367 400; sleep 1; python3 pp.py type "C:\\TD\\$1.mes"; python3 pp.py key Return; sleep 1.5
crop() { python3 pp.py shot "open-$1-$2" >/dev/null; convert "$W/shots/open-$1-$2.png" -crop 465x410+280+180 +repage "$W/e1/s/$1-$2.png"; }
crop $1 0
n=1
for y in 367 400 432 465; do python3 pp.py click 611 $y; sleep 1; crop $1 $n; python3 pp.py key Escape; sleep 1; n=$((n+1)); done
montage "$W"/e1/s/$1-{0,1,2,3,4}.png -tile 3x -geometry +3+3 -background '#404040' "$T/screen/$1.png"
