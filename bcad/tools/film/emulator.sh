#!/bin/bash
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")/.."
work=$PWD
: "${OLDCAD_DATA:?Set OLDCAD_DATA to the workshop folder}"
source "$OLDCAD_DATA/shared/tools/hidden-display.sh"
display=${BCAD_DISPLAY:-742}
case "$display" in 74[0-9]) ;; *) exit 2 ;; esac
export DISPLAY=:$display
unset XAUTHORITY
alive() {
    local pid
    [[ -s $1 ]] && read -r pid < "$1" && [[ $(cat "/proc/$pid/comm" 2>/dev/null) == "$2" ]] &&
        [[ $(ps -o stat= -p "$pid") != Z* ]]
}
stop() {
    if alive "$1" "$2"; then
        local pid
        read -r pid < "$1"
        kill -CONT "$pid"
        kill -TERM "$pid"
        for _ in {1..30}; do alive "$1" "$2" || break; sleep .1; done
        if alive "$1" "$2"; then kill -KILL "$pid"; fi
    fi
    : > "$1"
}
start() {
    if ! alive x.pid Xvfb; then
        if [[ -e /tmp/.X${display}-lock || -S /tmp/.X11-unix/X${display} ]] || xdpyinfo >/dev/null 2>&1; then
            echo "Display $DISPLAY is already in use" >&2
            exit 1
        fi
        nice -n 10 setsid Xvfb "$DISPLAY" -screen 0 1280x960x24 -nolisten tcp -noreset -extension GLX </dev/null >xvfb.log 2>&1 &
        echo $! >x.pid
    fi
    hidden_ready "$display"
    alive x.pid Xvfb
    if alive dos.pid dosbox-x; then echo "DOSBox-X is already running" >&2; exit 1; fi
    mkdir -p runtime
    nice -n 10 setsid env XDG_CONFIG_HOME="$work/runtime" XDG_DATA_HOME="$work/runtime" \
      python3 -I "$work/tools/isolate.py" dosbox-x -conf "$work/tools/dc.conf" \
      -set 'sdl usescancodes=true' -set 'sdl autolock=true' -set 'sdl mouse_emulation=locked' \
      -set 'ipx ipx=false' -set 'ethernet ne2000=false' \
      -c "mount c $work/c" -c 'c:' -c 'cd \BCAD' -c 'BCAD' \
      </dev/null >dosbox.log 2>&1 &
    echo $! >dos.pid
    for _ in {1..60}; do
        kill -0 "$(cat dos.pid)" 2>/dev/null || { tail -25 dosbox.log; exit 1; }
        window=$(xdotool search --onlyvisible --name 'DOS|dosbox' | tail -1 || true)
        if [[ -n "$window" ]]; then
            xdotool windowmove "$window" 0 0
            xdotool windowfocus "$window"
            return 0
        fi
        sleep .2
    done
    tail -25 dosbox.log
    return 1
}
cleanup() { stop dos.pid dosbox-x; stop x.pid Xvfb; }
case "$1" in
  serve)
    trap cleanup EXIT
    trap 'exit 0' TERM INT
    : > request
    start
    deadline=$((SECONDS + 3000))
    while (( SECONDS < deadline )) && alive x.pid Xvfb; do
        request=$(cat request)
        case "$request" in
          restart) : > request; stop dos.pid dosbox-x; start ;;
          stop) exit 0 ;;
        esac
        sleep .25
    done
    ;;
  request-restart) echo restart >request ;;
  request-stop) echo stop >request ;;
  pause) alive dos.pid dosbox-x && kill -STOP "$(cat dos.pid)" ;;
  resume) alive dos.pid dosbox-x && kill -CONT "$(cat dos.pid)" ;;
esac
