# box: (re)start Fast Plans in a running sandbox session, window at 0,0
W=$(dirname "$(dirname "$(readlink -f "$0")")"); export DISPLAY=:119
bash $W/scripts/run.sh 'cd "$WINEPREFIX/drive_c/Fast Plans61"; setsid wine fp61.exe >/dev/null 2>&1 & sleep 7'
bash $W/scripts/place.sh
import -window root $W/shots/go.png
