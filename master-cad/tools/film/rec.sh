# record every scene from a fresh start (run in the box): rec.sh [SCENE...]
cd ~/work/master-cad
if [ $# = 0 ]; then
  set -- A C Dd E F G H I I2 I3 J K L
  bash scripts/stop.sh; rm -f st/FERRY.OBJ
  bash scripts/start.sh >/dev/null 2>&1; sleep 45
fi
for n in "$@"; do
  timeout 900 python3 scripts/film.py -r $n > rec_$n.log 2>&1 || { echo FAIL $n; tail -5 rec_$n.log; break; }
  timeout 60 bash scripts/snap.sh save $n >/dev/null; echo "ok $n $(date +%T)"
done
