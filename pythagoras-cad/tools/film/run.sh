# run.sh NAME - fresh program, then play and record the whole script into take/NAME.mkv (run in the box)
W=~/work/pythagoras-cad; export SHOT=1
bash $W/tools/stop.sh >/dev/null 2>&1; sleep 3
bash $W/tools/start.sh 30 >/dev/null; export DISPLAY=:375
timeout 60 bash $W/tools/act.sh - "sleep 3" "key Return" "sleep 1.5" "click 926 17" "sleep 1.5" "move 640 400"
cd $W; timeout 560 python3 -I scripts/film.py $1
