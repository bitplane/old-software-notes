# start.sh : hidden display :266, openbox, Basilisk II (sandboxed, no network); waits for the Finder; pauses.
. ~/work/mac-two/scripts/lib.sh
[ -S /tmp/.X11-unix/X266 ] || { setsid Xvfb :266 -screen 0 1024x768x24 -nolisten tcp >$J/emu/xvfb.log 2>&1 & echo $! > $J/emu/xvfb.pid; sleep 2; }
setsid openbox >$J/emu/openbox.log 2>&1 & echo $! > $J/emu/openbox.pid; sleep 1
SDL_VIDEODRIVER=x11 setsid ${OLDCAD_DATA:-..}/tools/sandbox --display 266 $J -- \
 env SDL_VIDEODRIVER=x11 SDL_RENDER_DRIVER=software APPIMAGE=$J/dl/BasiliskII-x86_64.AppImage XDG_CACHE_HOME=$J/emu/cache \
 dbus-run-session -- $J/emu/b2/AppRun --config $J/emu/prefs </dev/null > >(grep --line-buffered -av "^Illegal instruction:" >$J/emu/b2.log) 2>&1 &
echo $! > $J/emu/b2.pid
sleep ${WAIT:-45}
grab ${1:-boot}
pause
