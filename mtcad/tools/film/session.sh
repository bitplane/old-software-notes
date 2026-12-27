#!/usr/bin/env bash
set -euo pipefail
work=$(cd "${MT_WORK:-$PWD}" && pwd)
display=${MT_DISPLAY:-:1009}
case "$display" in :100[0-9]) ;; *) echo 'Choose an assigned display from :1000 to :1009' >&2; exit 1;; esac
prefix="$work/runtime/box/pfx"
export DISPLAY="$display" XAUTHORITY="$work/xauth"
export WINEPREFIX="$prefix" WINEARCH=win64
export LOCPATH="$work/runtime/loc"
export WINEDEBUG=-all WINEDLLOVERRIDES='winemenubuilder.exe=d;mscoree=d;mshtml=d'
export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent
unset WAYLAND_DISPLAY WAYLAND_SOCKET XDG_RUNTIME_DIR SESSION_MANAGER
wine=/opt/wine-stable/bin
if [[ ${1:-} == env ]]; then shift; exec "$@"; fi
export LANG=ja_JP.UTF-8 LC_ALL=ja_JP.UTF-8
[[ -f "$prefix/drive_c/mtcw32/mtcw32.exe" ]]
if [[ -e "/tmp/.X11-unix/X${display#:}" || -e "/tmp/.X${display#:}-lock" ]]; then
    echo "Display $display is already in use" >&2
    exit 1
fi
umask 077
touch "$XAUTHORITY"
xauth -q add "$display" . "$(mcookie)"
Xvfb "$display" -screen 0 1100x800x24 -nolisten tcp -extension GLX -auth "$XAUTHORITY" >"$work/xvfb.log" 2>&1 &
xvfb_pid=$!
cleanup() {
    trap - EXIT
    "$wine/wineserver" -k >/dev/null 2>&1 || true
    [[ -z ${wm_pid:-} ]] || kill "$wm_pid" 2>/dev/null || true
    kill "$xvfb_pid" 2>/dev/null || true
    wait 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 0' HUP INT TERM
for attempt in {1..40}; do
    if xdpyinfo >/dev/null 2>&1; then break; fi
    kill -0 "$xvfb_pid"
    sleep .15
done
xdpyinfo >/dev/null
openbox --sm-disable >"$work/openbox.log" 2>&1 &
wm_pid=$!
cd "$prefix/drive_c/mtcw32"
"$wine/wine" explorer /desktop=mt,1024x740 'C:\mtcw32\mtcw32.exe' >"$work/wine.log" 2>&1 &
wine_pid=$!
printf 'session=%s Xvfb=%s openbox=%s Wine=%s\n' "$$" "$xvfb_pid" "$wm_pid" "$wine_pid"
wait "$wine_pid"
"$wine/wineserver" -w
