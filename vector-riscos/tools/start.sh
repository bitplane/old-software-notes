#!/bin/bash
# start.sh - in the box: hidden display :188 and one boxed RPCEmu (RISC OS 4.02, rpc4/), no network
J=$HOME/tmp/oc-learn-vector-riscos; SHOP=~/oldcad-data; cd $J
p=$(cat emu.pid 2>/dev/null); [ -n "$p" ] && tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q oc-learn-vector && { echo already; exit 1; }
if ! xdpyinfo -display :188 >/dev/null 2>&1; then setsid Xvfb :188 -screen 0 1024x800x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 2; fi
setsid timeout -k 5 14400 $SHOP/tools/sandbox --display 188 $J -- bash -c "cd rpc4 && exec env LD_LIBRARY_PATH=$J/root/usr/lib/x86_64-linux-gnu:$J/root/usr/lib/x86_64-linux-gnu/pulseaudio QT_QPA_PLATFORM=xcb LANG=C.UTF-8 ./rpcemu-recompiler" </dev/null >$J/emu.log 2>&1 &
echo $! >$J/emu.pid
for i in $(seq 30); do sleep .5; w=$(DISPLAY=:188 xdotool search --onlyvisible --name RPCEmu 2>/dev/null | tail -1); [ -n "$w" ] && break; done
sleep 1; DISPLAY=:188 xdotool windowmove $w 0 0 windowfocus $w; echo "400 300" >pos.txt; echo "window $w emu $(cat emu.pid) xvfb $(cat xvfb.pid)"
