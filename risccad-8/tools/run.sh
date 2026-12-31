# run.sh - Xvfb and one RPCEmu in the sandbox (no network), waits until booted, leaves it paused (SIGSTOP).
. "$(dirname "$0")/env.sh"; cd $W
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
  nice setsid Xvfb :$N -screen 0 1024x800x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid
  for i in $(seq 50); do xdpyinfo -display :$N >/dev/null 2>&1 && break; sleep .2; done
fi
p=$(cat emu.pid 2>/dev/null); [ -n "$p" ] && kill -0 $p 2>/dev/null && { echo "already running $p"; exit 1; }
LD_LIBRARY_PATH=$W/root/usr/lib/x86_64-linux-gnu:$W/root/usr/lib/x86_64-linux-gnu/pulseaudio \
  setsid timeout -k 5 ${SECS:-14400} $SHOP/tools/sandbox --display $N $W -- env QT_QPA_PLATFORM=xcb sh -c 'cd rpc4 && exec ./rpcemu-recompiler' </dev/null >emu.log 2>&1 &
echo $! >emu.pid
for i in $(seq 30); do sleep .5; kill -0 $(cat emu.pid) 2>/dev/null || { echo died; tail -20 emu.log; exit 1; }
  w=$(DISPLAY=:$N xdotool search --onlyvisible --name RPCEmu 2>/dev/null | tail -1); [ -n "$w" ] && break; done
sleep 1; DISPLAY=:$N xdotool windowmove $w 0 0 windowfocus $w; echo "window $w pid $(cat emu.pid)"; echo "400 300" > pos.txt
sleep ${BOOT:-30}; kill -STOP -- -$(cat emu.pid)
kill -CONT -- -$(cat emu.pid); DISPLAY=:$N import -window root shots/boot.png; kill -STOP -- -$(cat emu.pid)
