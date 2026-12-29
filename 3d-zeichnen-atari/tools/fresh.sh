T=$(dirname "$(readlink -f "$0")")
bash $T/stop.sh >/dev/null; bash $T/start.sh; bash $T/d.sh home d:263,214 w:6
