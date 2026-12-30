#!/usr/bin/env bash
# Run using tools/box, with a private copy of the prepared film.raw.
set -euo pipefail
work=$(realpath -e -- "$1")
number=${2#:}
[[ $(uname -n) == pc && $number =~ ^151[0-9]$ ]]
cd "$work"
test -f vm/film.raw
test ! -e "/tmp/.X11-unix/X$number"
test ! -e "/tmp/.X$number-lock"
test ! -e vm/monitor.sock
test ! -e vm/control.sock

if [[ ${3-} == private ]]; then
    # The private tools/sandbox container has an empty /tmp.
    [[ $HOME == "$work/home" && $USER == user ]]
    mkdir -p -m 1777 /tmp/.X11-unix
fi
unset WAYLAND_DISPLAY WAYLAND_SOCKET XAUTHORITY
export DISPLAY=:$number
Xvfb "$DISPLAY" -screen 0 1024x768x24 -nolisten tcp -noreset -extension GLX >vm/xvfb.log 2>&1 &
display_pid=$!
runner_pid=
cleanup() {
    if [[ -n $runner_pid ]]; then
        kill "$runner_pid" 2>/dev/null || true
        wait "$runner_pid" 2>/dev/null || true
    fi
    kill "$display_pid" 2>/dev/null || true
    wait "$display_pid" 2>/dev/null || true
    rm -f -- vm/monitor.sock vm/control.sock
}
trap cleanup EXIT
trap 'exit 143' TERM
trap 'exit 130' INT

for attempt in {1..50}; do
    xdpyinfo >/dev/null 2>&1 && break
    kill -0 "$display_pid"
    sleep .2
done
xdpyinfo >/dev/null 2>&1

repo=$(cd "$(dirname "$0")/../../../../.." && pwd)
sandbox=("$repo/tools/sandbox" --display "$number" "$work" --)
if [[ ${3-} == private ]]; then
    sandbox=()
fi
"${sandbox[@]}" \
    qemu-system-i386 -name mpd-film -machine pc,accel=tcg,usb=off -cpu pentium2 -m 256 \
    -nic none -serial none -parallel none -vga cirrus -no-reboot -rtc base=2007-01-15T12:00:00 \
    -display sdl,gl=off,show-cursor=off -full-screen \
    -drive file=vm/film.raw,format=raw,if=ide,index=0,cache=writeback \
    -monitor unix:vm/monitor.sock,server,nowait \
    -qmp unix:vm/control.sock,server,nowait \
    -sandbox on,obsolete=deny,elevateprivileges=deny,spawn=deny,resourcecontrol=deny &
runner_pid=$!
wait "$runner_pid"
