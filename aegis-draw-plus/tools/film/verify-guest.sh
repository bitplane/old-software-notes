#!/usr/bin/env bash
# Reopen the delivered Amiga resources in a separate private setup.
set -euo pipefail
session=$(realpath "${1:?Supply a fresh private verification setup}")
display=${2:?Supply the assigned display number}
drawings=$(realpath "${3:?Supply the fixture staging directory}")
[[ "$display" =~ ^87[0-9]$ ]]
cd "$session"
cp "$drawings"/{FORK.part,TOOLRACK.hcol} guest/
export DISPLAY=:"$display" XAUTHORITY="$PWD/run/Xauthority-$display"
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

open_type() {
    xdotool mousemove 90 30 mousedown 3 sleep .3 mousemove 103 84 sleep .4 \
        mousemove 207 84 sleep .32 mousemove 209 "$1" sleep .4 mouseup 3
    sleep 1.65
}

choose() {
    local probe
    probe=$(magick import -window root -crop 1x1+137+99 -format '%[pixel:p{0,0}]' info:)
    if [[ "$probe" == 'srgb(0,0,0)' ]]; then
        input 295,187,1
        sleep .8
        input 191,212,1
        sleep .8
        input 600,159,1 $(printf 'BackSpace %.0s' {1..18}) Return
        sleep 1.35
    fi
    input 550,335,1 $(printf 'BackSpace %.0s' {1..12}) "@$1" 326,378,1
}

printf 'Waiting for Workbench on %s\n' "$DISPLAY"
sleep 33
./replay.sh boot
./replay.sh page
printf 'Checking the stock part\n'
open_type 110
magick import -window root shots/part-request.png
choose FORK.part
sleep 3.5
menu 255 280 297
sleep 1.3
magick import -window root shots/part-stock.png
input 301,162,1 326,378,1
sleep 1.1
input 508,336,1,1
sleep 1.5
xdotool mousemove 780 382
magick import -window root shots/FORK.part.png

printf 'Checking the palette\n'
open_type 137
choose TOOLRACK.hcol
sleep 7.5
xdotool mousemove 704 30 mousedown 3 sleep .6
magick import -window root shots/palette-menu.png
xdotool mousemove 800 540 mouseup 3

printf 'Waiting for the filmed drawing and settings\n'
for ((attempt=0; attempt<100; attempt++)); do
    [[ -s "$drawings/TOOLRACK" && -s "$drawings/TOOLRACK.SET" ]] && break
    sleep 2
done
cp "$drawings"/{TOOLRACK,TOOLRACK.SET} guest/
open_type 84
sleep 1
input 95,211,1
sleep 2.1
choose TOOLRACK
sleep 16
menu 345 375 85
sleep 16
xdotool mousemove 920 580
magick import -window root shots/TOOLRACK.png

printf 'Checking the restored settings\n'
open_type 164
choose TOOLRACK.SET
sleep 12
menu 457 478 136
sleep 1.2
magick import -window root shots/TOOLRACK.SET.png
