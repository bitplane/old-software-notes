#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
source tools/hidden-display.sh
number=${1:?Use a free hidden display number}
[[ "$number" =~ ^[0-9]{3,4}$ ]] && ((10#$number >= 661)) || exit 2
[[ ! -e /tmp/.X"$number"-lock && ! -e /tmp/.X11-unix/X"$number" ]] || exit 2
export DISPLAY=:"$number" XAUTHORITY="$PWD/run/Xauthority-$number"
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json
export LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe LP_NUM_THREADS=2
ulimit -c 0
touch "$XAUTHORITY"
chmod 600 "$XAUTHORITY"
xauth -f "$XAUTHORITY" add "$DISPLAY" . "$(mcookie)"
: > run/control
nice -n 10 Xvfb "$DISPLAY" -screen 0 960x720x24 -nolisten tcp -auth "$XAUTHORITY" >run/xvfb.log 2>&1 &
display_pid=$!
child=''
stop_child() {
    if [[ -n "$child" ]] && kill -0 "$child" 2>/dev/null; then
        kill -CONT "$child"
        kill -TERM "$child"
        for ((attempt=0; attempt<20; attempt++)); do
            kill -0 "$child" 2>/dev/null || break
            sleep 0.1
        done
        if kill -0 "$child" 2>/dev/null; then kill -KILL "$child"; fi
        wait "$child" 2>/dev/null || true
    fi
}
cleanup() {
    stop_child
    child=$display_pid
    stop_child
}
trap cleanup EXIT
trap 'exit 0' HUP INT TERM
hidden_ready "$number"
start_emulator() {
    tools/launch.sh >run/uae.log 2>&1 &
    child=$!
}
start_emulator
for ((ticks=0; ticks<7200; ticks++)); do
    kill -0 "$display_pid" 2>/dev/null || exit 1
    kill -0 "$child" 2>/dev/null || exit 1
    if [[ -s run/control ]]; then
        read -r command < run/control || true
        : > run/control
        case "$command" in
            stop) exit;;
            restart) stop_child; start_emulator;;
            pause) kill -STOP "$child";;
            resume) kill -CONT "$child";;
        esac
    fi
    sleep 0.25
done
