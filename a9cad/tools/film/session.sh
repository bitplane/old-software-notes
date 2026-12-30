#!/usr/bin/env bash
# Run inside the workshop box. The host's ~/work/a9cad is ~/work/a9cad here.
set -euo pipefail
work=~/work/a9cad
shop=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)
export DISPLAY=:1540 WINEPREFIX=$work/wineprefix WINEDEBUG=-all
win='C:\Program Files (x86)\A9Tech\A9CAD\a9cad.exe'
mkdir -p "$work"
cd "$work"

launch() {
    setsid "$shop/tools/sandbox" --display 1540 "$work" -- "$@" >run.log 2>&1 &
    echo $! >run.pid
}

stop() {
    local pid
    if [ -f "$1.pid" ]; then
        read -r pid < "$1.pid"
        if [ -n "$pid" ] && [ "$(ps -o sid= -p "$pid" | tr -d ' ')" = "$pid" ]; then
            kill "$pid" 2>/dev/null || true
        fi
        rm -- "$1.pid"
    fi
}

case "${1:-}" in
    display)
        if [ -S /tmp/.X11-unix/X1540 ]; then
            echo 'Display :1540 already has an X server.' >&2
            exit 1
        fi
        setsid Xvfb :1540 -screen 0 1152x648x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
        echo $! >xvfb.pid
        for attempt in {1..30}; do
            if xdpyinfo >/dev/null 2>&1; then
                setsid openbox >openbox.log 2>&1 &
                echo $! >openbox.pid
                exit
            fi
            sleep .1
        done
        exit 1
        ;;
    setup)
        exec 9>setup.lock
        flock -n 9 || exit 0
        [ ! -e installer-started ] || exit 0
        "$shop/tools/sandbox" --display 1540 "$work" -- sh -ec '
            wineboot -i
            wine winecfg -v winxp
            wine reg add "HKCU\Software\Wine\X11 Driver" /v GrabPointer /d N /f
            wineserver -w
        '
        rm -f -- "$WINEPREFIX/dosdevices/z:"
        mkdir -p "$WINEPREFIX/drive_c/inst" "$WINEPREFIX/drive_c/drawings"
        cp "$shop/programs/a9cad/original/A9CADV2Setup.exe" "$WINEPREFIX/drive_c/inst/"
        launch sh -c 'wine explorer /desktop=a9,1152x648 "C:\inst\A9CADV2Setup.exe"; wineserver -w' 9>&-
        touch installer-started
        ;;
    start)
        launch sh -c 'wine explorer /desktop=a9,1152x648 "$1"; wineserver -w' sh "$win"
        ;;
    stop-app) stop run ;;
    stop) stop run; stop openbox; stop xvfb ;;
    *) echo "Usage: $0 display|setup|start|stop-app|stop" >&2; exit 2 ;;
esac
