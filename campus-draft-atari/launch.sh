#!/usr/bin/env bash
set -euo pipefail
edition=${1:-de}
case "$edition" in
    de) program=DRAFT.PRG ;;
    fr) program=ZZ_DRAFT.PRG ;;
    *) printf 'Use de or fr.\n' >&2; exit 2 ;;
esac
if (($#)); then shift; fi
work=${CAMPUS_WORK:-$HOME/tmp/oc-try-campus-draft-atari}
repo=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../.." && pwd)
hatari_root=$repo/shared/screening/cad-screen-3/root
rom_root=$repo/programs/st-cad-kidron/setup/emutos/emutos-512k-1.4
number=${CAMPUS_DISPLAY:-1550}
case "$number" in
    155[0-9]) ;;
    *) printf 'Use a hidden display number from 1550 to 1559.\n' >&2; exit 2 ;;
esac

cd "$work"
export DISPLAY=:$number
if xdpyinfo >/dev/null 2>&1; then
    printf 'Display %s is already running.\n' "$DISPLAY" >&2
    exit 1
fi
unset WAYLAND_DISPLAY WAYLAND_SOCKET
export SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy ALSOFT_DRIVERS=null
export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent
export LD_LIBRARY_PATH=$hatari_root/usr/lib/x86_64-linux-gnu
export XDG_CONFIG_HOME=$work/config
export XDG_DATA_HOME=$work/data
mkdir -p "$XDG_CONFIG_HOME" "$XDG_DATA_HOME" shots

xvfb_pid=
hatari_pid=
cleanup() {
    if [[ -n "$hatari_pid" ]]; then
        kill "$hatari_pid" 2>/dev/null || :
        wait "$hatari_pid" 2>/dev/null || :
    fi
    if [[ -n "$xvfb_pid" ]]; then
        kill "$xvfb_pid" 2>/dev/null || :
        wait "$xvfb_pid" 2>/dev/null || :
    fi
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

Xvfb "$DISPLAY" -screen 0 1280x800x24 -nolisten tcp -extension GLX >"xvfb-$number.log" 2>&1 &
xvfb_pid=$!
for _ in {1..50}; do
    if xdpyinfo >/dev/null 2>&1; then break; fi
    kill -0 "$xvfb_pid"
    sleep .1
done
kill -0 "$xvfb_pid"
xdpyinfo >/dev/null
program=${CAMPUS_PROGRAM:-$program}
auto=(--auto "C:\\$program")
if [[ ${CAMPUS_NO_AUTO:-0} = 1 ]]; then auto=(); fi
"$hatari_root/usr/bin/hatari" --confirm-quit off \
    --tos "${CAMPUS_ROM:-$rom_root/etos512us.img}" --machine st \
    --memsize 4 --monitor mono --sound off --mousewarp off \
    --statusbar off --drive-led off --window --zoom 1 --borders off \
    --frameskips 0 --fastfdc on --cmd-fifo "$work/hatari-$number.fifo" \
    --harddrive "$work/c-$edition" "${auto[@]}" "$@" >"hatari-$number.log" 2>&1 &
hatari_pid=$!
printf '%s %s %s\n' "$$" "$xvfb_pid" "$hatari_pid" >"pids-$number"
for _ in {1..50}; do
    window=$(xdotool search --onlyvisible --pid "$hatari_pid" 2>/dev/null | head -1 || :)
    if [[ -n "$window" ]]; then
        xdotool windowmove "$window" 0 0 windowfocus "$window"
        break
    fi
    kill -0 "$hatari_pid"
    sleep .1
done
wait "$hatari_pid"
