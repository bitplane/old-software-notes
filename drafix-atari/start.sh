#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 || $# -gt 3 || ! $2 =~ ^:([2-9]|[1-9][0-9]+)$ ]]; then
    echo "Usage: $0 WORK :HIDDEN_DISPLAY [DFX.PRG|DFXPORT.TOS|DFXSETUP.TOS|desktop]" >&2
    exit 2
fi

notes=$(cd -- "$(dirname -- "$0")" && pwd)
workshop=$(realpath -- "$notes/../../../..")
runtime="$workshop/shared/screening/cad-screen-3/root"
rom="$workshop/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img"
archive="$workshop/programs/drafix-atari/original/USER_016.LZH"
program=${3:-DFX.PRG}
case $program in
    DFX.PRG|DFXPORT.TOS|DFXSETUP.TOS) autostart=(--auto "C:\\$program") ;;
    desktop) autostart=() ;;
    *) echo "Unknown startup program $program" >&2; exit 2 ;;
esac

export DISPLAY="$2"
display_number=${DISPLAY#:}
if [[ -e /tmp/.X11-unix/X$display_number || -e /tmp/.X$display_number-lock ]]; then
    echo "Display $DISPLAY is taken. Use a free assigned display." >&2
    exit 1
fi

mkdir -p -- "$1"
cd -- "$1"
if [[ ! -f st/dfx.prg && ! -f st/DFX.PRG ]]; then
    mkdir -p st
    (cd st && lha x "$archive")
fi
source "$workshop/shared/tools/hidden-display.sh"
export LD_LIBRARY_PATH="$runtime/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
# Keep Hatari's own files (hatari.nvram) in the work folder, not in the real home folder.
export HOME="$PWD/home" XDG_CONFIG_HOME="$PWD/home/.config" XDG_DATA_HOME="$PWD/home/.local/share" XDG_CACHE_HOME="$PWD/home/.cache"
mkdir -p "$XDG_CONFIG_HOME" "$XDG_DATA_HOME" "$XDG_CACHE_HOME"
ulimit -c 0
touch hatari.cfg

Xvfb "$DISPLAY" -screen 0 640x400x24 -nolisten tcp -extension GLX > xvfb.log 2>&1 &
xvfb_pid=$!
cleanup_display() {
    kill "$xvfb_pid" 2>/dev/null || true
    wait "$xvfb_pid" 2>/dev/null || true
}
trap cleanup_display EXIT
hidden_ready "$display_number"
kill -0 "$xvfb_pid"

"$runtime/usr/bin/hatari" --configfile "$PWD/hatari.cfg" --tos "$rom" \
    --machine st --memsize 4 --monitor mono --sound off --confirm-quit off \
    --fullscreen --zoom 1 --statusbar off --drive-led off --mousewarp off --fastfdc on \
    --printer "$PWD/printer.out" --rs232-in /dev/null --rs232-out "$PWD/plotter.out" \
    --cmd-fifo "$PWD/hatari.fifo" --harddrive "$PWD/st" "${autostart[@]}" > hatari.log 2>&1 &
hatari_pid=$!
printf '%s\n' "$hatari_pid" > hatari.pid
trap 'kill "$hatari_pid" 2>/dev/null || true' INT TERM
wait "$hatari_pid"
