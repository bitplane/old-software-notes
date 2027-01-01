# WORKSHOP = the folder of the workshop that has tools/sandbox and tools/pause
cd ~/work/printcadd-3d; . ./hidden-display.sh
xdpyinfo -display :548 >/dev/null 2>&1 || { setsid Xvfb :548 -screen 0 1280x960x24 >xvfb.log 2>&1 </dev/null & echo $! > x.pid; hidden_ready 548 || exit 1; }
setsid $WORKSHOP/tools/sandbox --display 548 ~/work/printcadd-3d -- bash scripts/dos.sh >dosbox.log 2>&1 </dev/null & echo $! > u.pid
export DISPLAY=:548
for i in $(seq 40); do w=$(xdotool search --onlyvisible --name DOS 2>/dev/null | head -1); [ -n "$w" ] && break; sleep .3; done
xdotool windowmove $w 0 0; xdotool windowfocus $w; sleep 3; import -window root shots/boot.png; echo window $w
