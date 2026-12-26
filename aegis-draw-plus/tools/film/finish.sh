#!/usr/bin/env bash
# Capture and check a cold reopen of the filmed native save.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd -P)
session=$(realpath "${1:?Supply the private construction directory}")
display=${2:?Supply the assigned display number}
capture=$(realpath "${3:-$here}")
[[ "$display" =~ ^87[0-9]$ ]]
cd "$session"
test -s guest/TOOLRACK
export DISPLAY=:"$display" XAUTHORITY="$PWD/run/Xauthority-$display" RACK_COLD_OPEN=1
source tools/cad-ui.sh
tools/session.sh "$display" &
session_pid=$!
cleanup() {
    if kill -0 "$session_pid" 2>/dev/null; then
        printf 'stop\n' > run/control
        wait "$session_pid" || true
    fi
}
trap cleanup EXIT
trap 'exit 130' INT TERM

printf 'Waiting for Workbench on %s\n' "$DISPLAY"
sleep 33
./replay.sh boot
drag 841 486 898 576
sleep 4
python3 "$here/record.py" construction "$session" "$display" "$capture" --takes 33 34 --name take33

printf 'Saving and reloading the numeric grid settings\n'
"$here/actions.sh" 06
"$here/actions.sh" 07
"$here/actions.sh" 27
"$here/exports.sh" settings
sleep 12
xdotool mousemove 90 30 mousedown 3 sleep .3 mousemove 103 84 sleep .4 \
    mousemove 207 84 sleep .32 mousemove 209 164 sleep .4 mouseup 3
sleep 1.65
input 550,335,1 $(printf 'BackSpace %.0s' {1..12}) @TOOLRACK.SET 326,378,1
sleep 14
menu 457 478 136
sleep 1.2
magick import -window root shots/TOOLRACK.SET.png
