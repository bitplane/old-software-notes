# run.sh - Xvfb and one RPCEmu in the sandbox (no network), then wait for RISC OS to boot and pause it.
. "$(dirname "$0")/env.sh"; cd $W
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
  nice setsid Xvfb :$N -screen 0 1024x800x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid
  for i in $(seq 50); do xdpyinfo -display :$N >/dev/null 2>&1 && break; sleep .3; done
fi
p=$(pid); [ -n "$p" ] && kill -0 $p 2>/dev/null && { echo "already running $p"; exit 1; }
LD_LIBRARY_PATH=$W/root/usr/lib/x86_64-linux-gnu:$W/root/usr/lib/x86_64-linux-gnu/pulseaudio \
  setsid nice timeout -k 5 ${SECS:-9000} $SHOP/tools/sandbox --display $N $W -- env QT_QPA_PLATFORM=xcb sh -c 'cd rpc4 && exec ./rpcemu-recompiler' </dev/null >emu.log 2>&1 &
echo $! >emu.pid
for i in $(seq 30); do sleep .5; kill -0 $(cat emu.pid) 2>/dev/null || { echo died; tail -20 emu.log; exit 1; }
  w=$(xdotool search --onlyvisible --name RPCEmu 2>/dev/null | tail -1); [ -n "$w" ] && break; done
sleep 1; xdotool windowmove $w 0 0 windowfocus $w; echo "window $w pid $(cat emu.pid)"; echo "400 300" > pos.txt
sleep ${BOOT:-25}
import -window root shots/boot.png; pause
