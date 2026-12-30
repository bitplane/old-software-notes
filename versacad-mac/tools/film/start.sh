#!/bin/bash
# Inside the box: hidden display :388, openbox, Basilisk II without network. Records the process ids.
W=${WORK:?set WORK to the work folder}
export DISPLAY=:388
[ -S /tmp/.X11-unix/X388 ] || { setsid Xvfb :388 -screen 0 1024x768x24 -nolisten tcp >$W/emu/xvfb.log 2>&1 </dev/null & echo $! > $W/emu/xvfb.pid; sleep 2; }
setsid openbox >$W/emu/openbox.log 2>&1 </dev/null & echo $! > $W/emu/openbox.pid; sleep 1
SDL_VIDEODRIVER=x11 setsid ${WORKSHOP:?set WORKSHOP to the workshop folder}/tools/sandbox --display 388 $W -- \
 env SDL_VIDEODRIVER=x11 SDL_RENDER_DRIVER=software APPIMAGE=$W/dl/BasiliskII-x86_64.AppImage XDG_CACHE_HOME=$W/emu/cache \
 dbus-run-session -- $W/emu/b2/AppRun --config $W/emu/prefs </dev/null > >(grep --line-buffered -av "^Illegal instruction:" >$W/emu/b2.log) 2>&1 &
echo $! > $W/emu/b2.pid
sleep ${1:-40}
