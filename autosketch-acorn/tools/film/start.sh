#!/bin/bash
# start.sh - in the box: hidden display and one boxed RPCEmu (RISC OS 4.02 in $W/rpc4, its Qt libraries in $W/root), no network.
# W = work folder (default: the folder above this script), DN = display number (default 366)
W=${W:-$(cd "$(dirname "$0")/.." && pwd)}; DN=${DN:-383}; SHOP=${SHOP:?set SHOP to the workshop folder, the one with tools/sandbox}; cd "$W" || exit 1
p=$(cat emu.pid 2>/dev/null); [ -n "$p" ] && tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q -- "$W" && { echo already running; exit 1; }
if ! xdpyinfo -display :$DN >/dev/null 2>&1; then setsid Xvfb :$DN -screen 0 1024x800x24 -nolisten tcp </dev/null >xvfb.log 2>&1 & echo $! >xvfb.pid; sleep 2; fi
setsid timeout -k 5 7200 $SHOP/tools/sandbox --display $DN "$W" -- bash -c "cd rpc4 && exec env LD_LIBRARY_PATH=$W/root/usr/lib/x86_64-linux-gnu:$W/root/usr/lib/x86_64-linux-gnu/pulseaudio QT_QPA_PLATFORM=xcb LANG=C.UTF-8 ./rpcemu-recompiler" </dev/null >emu.log 2>&1 &
echo $! >emu.pid
for i in $(seq 40); do sleep .5; w=$(DISPLAY=:$DN xdotool search --onlyvisible --name RPCEmu 2>/dev/null | tail -1); [ -n "$w" ] && break; done
sleep 1; DISPLAY=:$DN xdotool windowmove $w 0 0 windowfocus $w; echo "window $w emu $(cat emu.pid) xvfb $(cat xvfb.pid 2>/dev/null)"
