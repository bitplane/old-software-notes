. "$(dirname "$0")/env.sh"
[ -S /tmp/.X11-unix/X$D ] && { echo ":$D already there"; exit 0; }
setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp -extension MIT-SHM >$J/xvfb.log 2>&1 & echo $! > $J/xvfb.pid
sleep 2
DISPLAY=:$D setsid openbox >$J/openbox.log 2>&1 & echo $! > $J/openbox.pid
sleep 1
