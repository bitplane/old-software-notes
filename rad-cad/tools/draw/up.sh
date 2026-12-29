#!/bin/bash
# s/up.sh - hidden display :207 and Rad CAD in DOSBox-X inside the sandbox (inside the box)
cd ~/work/rad-cad-data; . ./hidden-display.sh
xdpyinfo -display :207 >/dev/null 2>&1 && { echo "display :207 is already in use"; exit 1; }
setsid Xvfb :207 -screen 0 1280x960x24 >xvfb.log 2>&1 < /dev/null & X=$!; hidden_ready 207 || exit 1
rm -f s/dbx.log
setsid $WORKSHOP/tools/sandbox --display 207 $PWD -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy SDL_VIDEO_WINDOW_POS=0,0 dosbox-x -conf $PWD/rad.conf -set "cpu cycles=fixed ${1:-25000}" -c "mount c $PWD/c" -c "c:" -c "cd \\WORK" -c "\\RAD\\RADCAD" >dosbox.log 2>&1 < /dev/null & U=$!
echo "$X $U" > s/ids; : > pids
sleep 7; export DISPLAY=:207; w=$(xdotool search --onlyvisible --name DOSBox | head -1); [ -n "$w" ] && { xdotool windowmove $w 0 0; xdotool windowfocus $w; }
echo "xvfb $X sandbox $U window $w"; import -window root shots/boot.png
