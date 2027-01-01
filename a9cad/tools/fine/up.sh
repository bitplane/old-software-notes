# hidden display :476 in the box (run with tools/box bash)
cd ~/work/a9cad
source "${WORKSHOP:-$HOME/tmp/workshop}/shared/tools/hidden-display.sh" 2>/dev/null || true
if [ ! -S /tmp/.X11-unix/X476 ]; then
  setsid Xvfb :476 -screen 0 1024x768x24 -nolisten tcp +extension XTEST -extension MIT-SHM >xvfb.log 2>&1 & echo $! > xvfb.pid; sleep 1
  DISPLAY=:476 setsid openbox >openbox.log 2>&1 & echo $! > openbox.pid
fi
