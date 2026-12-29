# hidden display :110 in the box (run with tools/box bash)
cd ~/work/a9cad
source ~/oldcad-data/shared/tools/hidden-display.sh 2>/dev/null || true
if [ ! -S /tmp/.X11-unix/X110 ]; then
  setsid Xvfb :110 -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 & echo $! > xvfb.pid; sleep 1
  DISPLAY=:110 setsid openbox >openbox.log 2>&1 & echo $! > openbox.pid
fi
