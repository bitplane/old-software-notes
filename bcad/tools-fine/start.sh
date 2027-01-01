# start bCAD afresh on display 554, catch the mouse, one new full-screen drawing
cd ~/work/bcad; export DISPLAY=:554
[ -S /tmp/.X11-unix/X554 ] || { setsid Xvfb :554 -screen 0 1440x960x24 </dev/null >my/xvfb.log 2>&1 & echo $! > my/x.pid; sleep 2; }
setsid $WORKSHOP/tools/sandbox --display 554 ~/work/bcad -- dosbox-x -conf ~/work/bcad/tools/dc.conf -set "sdl usescancodes=true" -set "sdl autolock=true" -set "sdl mouse_emulation=locked" -set "cpu cycles=fixed 25000" -c "mount c ~/work/bcad/c" -c "c:" -c "cd \\bcad" -c "bcad" </dev/null >my/dosbox.log 2>&1 &
echo $! > my/dos.pid
sleep 8; w=$(xdotool search --onlyvisible --name "DOS|dosbox" | tail -1); xdotool windowmove $w 0 0; xdotool windowfocus $w; sleep 1; xdotool mousemove 900 700 click 1; sleep 1
