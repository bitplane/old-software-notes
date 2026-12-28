#!/bin/bash
# Start or stop only this recording's private Wine/Xvfb session.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
export DISPLAY=${DISPLAY:-:1731}
[[ $DISPLAY =~ ^:173[0-9]$ ]] || { echo "Use an assigned hidden display" >&2; exit 1; }
export WINEPREFIX=$PWD/wine WINEDEBUG=-all WINEDLLOVERRIDES=winemenubuilder.exe=d
export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent
unset WAYLAND_DISPLAY WAYLAND_SOCKET
run_dir="$PWD/session-${DISPLAY#:}"
mkdir -p "$run_dir"

start() {
    local name=$1
    shift
    setsid -f bash -c 'printf "%s\n" "$$" > "$1"; shift; exec "$@"' bash \
        "$run_dir/$name.pid" "$@" > "$run_dir/$name.log" 2>&1 < /dev/null
}
start_cad() {
    (cd "$WINEPREFIX/drive_c/FCAD5LT/FCAD_BIN"
     start cad wine 'C:\FCAD5LT\FCAD_BIN\FCAD5LT.exe')
}
stop_pid() {
    local name=$1
    local pid expected
    expected=$name
    [[ $name == xvfb ]] && expected=Xvfb
    read -r pid < "$run_dir/$name.pid"
    [[ $pid =~ ^[0-9]+$ ]] || return 1
    if [[ $(ps -p "$pid" -o sid= | tr -d ' ') == "$pid" &&
          $(ps -p "$pid" -o comm=) == "$expected" ]]; then
        kill "$pid"
    fi
}
case ${1:-} in
    start)
        if xdpyinfo >/dev/null 2>&1; then
            echo "Display $DISPLAY is in use" >&2
            exit 1
        fi
        start xvfb Xvfb "$DISPLAY" -screen 0 1280x800x24 -nolisten tcp -extension GLX
        for attempt in {1..30}; do
            xdpyinfo >/dev/null 2>&1 && break
            sleep 0.2
        done
        xdpyinfo >/dev/null
        start openbox openbox
        start_cad
        ;;
    relaunch)
        xdpyinfo >/dev/null
        if wmctrl -l | grep -q 'FelixCAD'; then
            echo "Close FelixCAD before relaunching" >&2
            exit 1
        fi
        start_cad
        ;;
    stop)
        if xdpyinfo >/dev/null 2>&1 && wmctrl -l | grep -q 'FelixCAD'; then
            echo "Close FelixCAD before stopping the session" >&2
            exit 1
        fi
        wineserver -k || true
        stop_pid openbox
        stop_pid xvfb
        ;;
    *)
        echo "Usage: $0 {start|relaunch|stop}" >&2
        exit 2
        ;;
esac
