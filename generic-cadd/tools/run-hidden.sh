#!/bin/bash
# Run from a terminal and keep it open while using CADD.
set -eu
ulimit -c 0

if [[ $# != 3 || ! $3 =~ ^[0-9]+$ || $3 -lt 661 ]]; then
    echo "Usage: run-hidden.sh WORKSHOP_ROOT WORK_DIR DISPLAY_NUMBER" >&2
    exit 2
fi
workshop=$(realpath -e -- "$1")
work=$(realpath -e -- "$2")
display_number=$3
script_dir=$(cd -- "$(dirname -- "$0")" && pwd)
case "$work/" in
    "$workshop/"*) echo "Use a private copy outside the workshop" >&2; exit 2 ;;
esac

cd -- "$work"
test -f pc.conf
test -f c/GC/CADD.EXE
mkdir -p sandbox-home
source "$workshop/shared/tools/hidden-display.sh"
export DISPLAY=":$display_number"
if timeout 2s xdpyinfo -display "$DISPLAY" >/dev/null 2>&1 ||
    [[ -e /tmp/.X11-unix/X$display_number || -e /tmp/.X$display_number-lock ]]; then
    echo "Display $DISPLAY is in use" >&2
    exit 1
fi

nice -n 10 Xvfb "$DISPLAY" -nolisten tcp -extension GLX -screen 0 1440x960x24 >xvfb-local.log 2>&1 &
x_pid=$!
dos_pid=
cleanup() {
    if [[ -n $dos_pid ]] && kill -0 "$dos_pid" 2>/dev/null; then
        kill -TERM "$dos_pid" 2>/dev/null || true
        kill -CONT "$dos_pid" 2>/dev/null || true
    fi
    kill -TERM "$x_pid" 2>/dev/null || true
    : > pids
}
trap cleanup EXIT
trap 'exit 0' TERM INT
kill -0 "$x_pid"
hidden_ready "$display_number"
kill -0 "$x_pid"
nice -n 10 python3 -I "$script_dir/sandbox.py" dosbox-x -conf pc.conf \
    -set 'cpu cycles=fixed 12000' -c "mount c $PWD/c" -c "config -securemode" \
    -c 'c:' -c 'cd GC' -c cadd >dosbox-local.log 2>&1 &
dos_pid=$!
printf '%s %s\n' "$x_pid" "$dos_pid" > pids
for tick in $(seq 1 1800); do
    kill -0 "$dos_pid" 2>/dev/null || exit 1
    sleep 1
done
