# inside box: restart.sh [ARGS] : stop our DOSBox-X (by saved pid) and start again, to the logo clicked away
W=~/work/micro-cad; T=$(dirname "$(readlink -f "$0")")
p=$(cat $W/dosbox.pid); kill $p 2>/dev/null; sleep 1.5
ARGS="$*" B=$W bash $T/start.sh; sleep 5; D=${D:-117} B=$W bash $T/drive.sh p:400,250 c w:1.5 c w:1.5
