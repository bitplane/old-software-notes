# tools/box env SHOP=... bash reopen.sh : fresh start, load the film's drawing, then the saved boat position; pictures in shots/
export WORK=~/work/3d-zeichnen-atari; cd $WORK/scripts
bash stop.sh >/dev/null 2>&1; BOOT=12 bash start.sh; DISPLAY=:369 xdotool mousemove 320 200
timeout 120 python3 -u run.py 'boot()' 'files(31,"ROWHOME.CRD"); s.wait(4); s.shot("reopen")' 'files(143,"BOAT.PO"); s.move(600,390); k("C",4); s.shot("reopen-boat")'
bash stop.sh all
