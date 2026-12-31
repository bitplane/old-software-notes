# start.sh [SHOT] : hidden display :395, openbox, Basilisk II (sandboxed, no network); waits for the Finder; pauses.
. $HOME/work/minicad-mac-1/scripts/lib.sh
[ -S /tmp/.X11-unix/X395 ] || { setsid Xvfb :395 -screen 0 1024x768x24 -nolisten tcp >$J/emu/xvfb.log 2>&1 </dev/null & echo $! > $J/emu/xvfb.pid; sleep 2; }
kill -0 $(cat $J/emu/openbox.pid 2>/dev/null) 2>/dev/null || { setsid openbox >$J/emu/openbox.log 2>&1 </dev/null & echo $! > $J/emu/openbox.pid; sleep 1; }
SDL_VIDEODRIVER=x11 setsid $W_/tools/sandbox --display 395 $J -- \
 env SDL_VIDEODRIVER=x11 SDL_RENDER_DRIVER=software APPIMAGE=$J/dl/BasiliskII-x86_64.AppImage XDG_CACHE_HOME=$J/emu/cache \
 dbus-run-session -- $J/emu/b2/AppRun --config $J/emu/prefs </dev/null > >(grep --line-buffered -av "^Illegal instruction:" >$J/emu/b2.log) 2>&1 &
echo $! > $J/emu/b2.pid
sleep ${WAIT:-40}
grab ${1:-boot}
pause
