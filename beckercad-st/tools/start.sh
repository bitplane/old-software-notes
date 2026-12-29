#!/usr/bin/env bash
set -euo pipefail

usage() {
    echo 'Usage: start.sh {129|12} {1570..1579}' >&2
    exit 2
}
[[ $# == 2 && $1 =~ ^(129|12)$ && $2 =~ ^157[0-9]$ ]] || usage
version=$1
display_number=$2
repo=$(cd "$(dirname "$(readlink -f "$0")")/../../../../.." && pwd)
work=${BECKERCAD_WORK:-$HOME/tmp/oc-try-beckercad-st}
base=$repo/programs/cad-3d/setup
run=$work/v$version
. "$repo/shared/tools/hidden-display.sh"
export DISPLAY=:$display_number
export XDG_CONFIG_HOME=$run/config
export LD_LIBRARY_PATH=$base/root/usr/lib/x86_64-linux-gnu

mkdir -p "$XDG_CONFIG_HOME"
cd "$run"
if [[ -e /tmp/.X11-unix/X$display_number || -e /tmp/.X$display_number-lock ]]; then
    echo "Display $DISPLAY is already allocated" >&2
    exit 1
fi
Xvfb "$DISPLAY" -screen 0 1400x1000x24 -extension GLX -nolisten tcp >xvfb.log 2>&1 &
xpid=$!
hatpid=
cleanup() {
    if [[ -n $hatpid ]]; then
        kill "$hatpid" 2>/dev/null || true
        wait "$hatpid" 2>/dev/null || true
    fi
    kill "$xpid" 2>/dev/null || true
    wait "$xpid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
hidden_ready "$display_number"
kill -0 "$xpid"

disk=beckercad_us_1_29_abacus_software_system_disk.st
if [[ $version == 12 ]]; then
    disk=beckercad_1_2_abacus_software_a.msa
fi
if [[ ! -f $run/drawings.st ]]; then
    "$base/root/usr/bin/hmsa" "$run/drawings.st" DS
fi
"$base/root/usr/bin/hatari" --tos "${BECKERCAD_ROM:-$base/emutos/emutos-512k-1.4/etos512us.img}" \
    --machine st --memsize 4 --monitor "${BECKERCAD_MONITOR:-mono}" --sound off --fastfdc on \
    --statusbar off --drive-led off --borders off --zoom 1 --confirm-quit off --mousewarp off \
    --disk-a "$work/disks/$disk" --disk-b "$run/drawings.st" --protect-floppy auto \
    --harddrive "$run/c" \
    --auto "${BECKERCAD_AUTO:-C:\BCAD.PRG}" >hatari.log 2>&1 &
hatpid=$!
window=
for ((i=0; i<50; i++)); do
    window=$(xdotool search --onlyvisible --pid "$hatpid" | head -n 1 || true)
    [[ -n $window ]] && break
    kill -0 "$hatpid"
    sleep 0.2
done
[[ -n $window ]]
xdotool windowmove "$window" 0 0 windowfocus "$window"
printf '%s\n' "$hatpid" >hatari.pid
printf '%s\n' "$window" >window
printf 'Hatari PID %s, window %s on %s\n' "$hatpid" "$window" "$DISPLAY"
wait "$hatpid"
