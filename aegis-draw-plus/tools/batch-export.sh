#!/bin/bash
set -eu
source tools/cad-ui.sh
window=$(xdotool search --onlyvisible --name .)
alive() { xdotool getwindowname "$window" >/dev/null; }

open_fixture() {
    menu 90 99 84 211 84
    sleep 1.3
    probe=$(magick import -window root -crop 1x1+62+110 -format '%[pixel:p{0,0}]' info:)
    if [[ "$probe" == 'srgb(0,0,73)' ]]; then
        input 95,211,1
        sleep 1.4
    fi
    input 550,335,1 "@$1" 326,378,1
    sleep 7.5
    magick import -window root "shots/reopen-$1.png"
}

wait_export() {
    local output=$1 type=$2
    for ((attempt=0; attempt<75; attempt++)); do
        alive || return 1
        if [[ -f "$output" ]] && python3 -I tools/export_complete.py "$type" "$output"; then
            sleep .5
            return
        fi
        sleep 1
    done
    printf 'Timed out reading %s\n' "$output" >&2
    magick import -window root shots/batch-failure.png
    return 1
}

current=${CURRENT_DRAWING:-EMPTY}
for name in "$@"; do
    alive
    printf '%s %s opening\n' "$(date +%T)" "$name"
    if [[ "$name" != "$current" ]]; then
        open_fixture "$name"
        current=$name
    else
        magick import -window root "shots/reopen-$name.png"
    fi

    bitmap="guest/$name.hpic"
    if [[ ! -e "$bitmap" ]]; then
        printf '%s %s bitmap\n' "$(date +%T)" "$name"
        menu 90 98 137 209 191
        sleep 2.2
        input 550,335,1 "@$name" 326,378,1
    fi
    wait_export "$bitmap" iff

    plot="guest/$name.HPGL"
    if [[ ! -e "$plot" ]]; then
        printf '%s %s plot\n' "$(date +%T)" "$name"
        menu 90 98 137 209 244
        sleep 1.2
        input 342,212,1
        sleep 1.5
        input 550,335,1 "@$name.HPGL" 326,378,1
    fi
    wait_export "$plot" plot
    printf '%s %s complete\n' "$(date +%T)" "$name"
done
