#!/bin/bash
# start.sh - in the box: hidden display :185 and one boxed RPCEmu on it (no network). Longest life 3 hours.
J=${J:-$HOME/work/procad-plus}; WORKSHOP=${WORKSHOP:?set WORKSHOP to the workshop folder}; cd $J
if ! xdpyinfo -display :185 >/dev/null 2>&1; then setsid Xvfb :185 -screen 0 1024x800x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 2; fi
cd $WORKSHOP
setsid timeout -k 5 10800 tools/sandbox --display 185 $J -- bash -c "cd rpc && exec env LD_LIBRARY_PATH=$J/root/usr/lib/x86_64-linux-gnu:$J/root/usr/lib/x86_64-linux-gnu/pulseaudio QT_QPA_PLATFORM=xcb LANG=C.UTF-8 ./rpcemu-recompiler" </dev/null >$J/emu.log 2>&1 &
echo $! >$J/emu.pid
for i in $(seq 30); do sleep .5; w=$(DISPLAY=:185 xdotool search --onlyvisible --name RPCEmu 2>/dev/null | tail -1); [ -n "$w" ] && break; done
sleep 1; DISPLAY=:185 xdotool windowmove $w 0 0 windowfocus $w; echo "window $w emu $(cat $J/emu.pid) xvfb $(cat $J/xvfb.pid)"
