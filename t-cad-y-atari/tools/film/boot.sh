# boot.sh: fresh Hatari, wait for the title, leave it
cd ~/work/t-cad-y-atari; [ -f hatari.pid ] && bash scripts/stop.sh; sleep 1
bash scripts/start.sh >/dev/null; sleep 4
export DISPLAY=:357; xdotool mousemove 320 200; xdotool key space; sleep 3
