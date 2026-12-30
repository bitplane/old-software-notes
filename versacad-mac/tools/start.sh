#!/bin/bash
# start.sh N : hidden display :N, openbox, Basilisk II (sandboxed, no network). Run inside tools/box.
D=${1:-226}; J=$HOME/work/versacad-mac; B=$J
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$J/emu/xvfb.log 2>&1 & echo $! > $J/emu/xvfb.pid; sleep 2; }
DISPLAY=:$D setsid openbox >$J/emu/openbox.log 2>&1 & echo $! > $J/emu/openbox.pid; sleep 1
SDL_VIDEODRIVER=x11 setsid ${WORKSHOP:?set WORKSHOP to the workshop folder}/tools/sandbox --display $D $B -- \
 env SDL_VIDEODRIVER=x11 SDL_RENDER_DRIVER=software APPIMAGE=$B/dl/BasiliskII-x86_64.AppImage XDG_CACHE_HOME=$B/emu/cache \
 dbus-run-session -- $B/emu/b2/AppRun --config $B/emu/${PREFS:-prefs} </dev/null > >(grep --line-buffered -av "^Illegal instruction:" >$J/emu/b2.log) 2>&1 &
echo $! > $J/emu/b2.pid
