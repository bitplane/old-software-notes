#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd -P)
session=$(realpath "${1:?Supply the private construction directory}")
display=${2:?Supply the assigned display number}
reference=$(realpath "${3:?Supply the rehearsed drawing for comparison}")
capture=$(realpath "${4:-$here}")
[[ "$display" =~ ^87[0-9]$ ]]
cd "$session"
export DISPLAY=:"$display" XAUTHORITY="$PWD/run/Xauthority-$display"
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
magick import -window root shots/recovery-boot.png
probe=$(magick shots/recovery-boot.png -format '%[pixel:p{600,110}]' info:)
[[ "$probe" == 'srgb(252,252,252)' || "$probe" == 'srgb(255,255,255)' ]]
./replay.sh page
"$here/actions.sh" 06
for stage in fork group array rail pitch title blue tooth rake neighbor; do
    printf 'Restoring %s\n' "$stage"
    ./replay.sh "$stage"
done
magick import -window root shots/recovery-neighbor.png
"$here/actions.sh" 27
"$here/actions.sh" 28
python3 "$here/record.py" construction "$session" "$display" "$capture" --takes 29 32 \
    --name take29 --reference "$reference"
"$here/exports.sh" settings
sleep 14
python3 "$here/record.py" construction "$session" "$display" "$capture" --takes 33 34 --name take33
source tools/cad-ui.sh
xdotool mousemove 90 30 mousedown 3 sleep .3 mousemove 103 84 sleep .4 \
    mousemove 207 84 sleep .32 mousemove 209 164 sleep .4 mouseup 3
sleep 1.65
input 550,335,1 $(printf 'BackSpace %.0s' {1..12}) @TOOLRACK.SET 326,378,1
sleep 14
menu 457 478 136
sleep 1.2
magick import -window root shots/TOOLRACK.SET.png
