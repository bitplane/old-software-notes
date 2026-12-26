#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd -P)
: "${DISPLAY:?Set the assigned hidden display}"
[[ "$DISPLAY" =~ ^:87[0-9]$ && "${XAUTHORITY:-}" == "$PWD/run/Xauthority-${DISPLAY#:}" ]]
source tools/cad-ui.sh

move() { python3 "$here/move.py" "$@"; }
point() {
    local x y count
    IFS=, read -r x y count <<< "$1"
    move "$x" "$y" "${2:-.32}"
    if [[ "${count:-1}" == 2 ]]; then input "$x,$y,1,1"; else input "$x,$y,1"; fi
}
pick() {
    local from=$1 x=$2 y=$3
    shift 3
    move "$from" 30 .40
    xdotool mousedown 3
    sleep .28
    move "$x" "$y" .32
    sleep .55
    if [[ $# == 2 ]]; then
        xdotool mousemove "$1" "$y" sleep .32 mousemove "$1" "$2"
        sleep .48
    fi
    xdotool mouseup 3
    sleep .38
}
edit_field() {
    point "$1"
    input $(printf 'BackSpace %.0s' {1..12}) "@$2"
}
font_dialog() { pick 457 461 296; }
font_fields() {
    edit_field 234,255 "$1"
    edit_field 435,255 "$2"
    sleep .45
    point 124,327
    sleep .45
}
box() {
    point "$1"
    sleep .45
    point "$2" .68
    sleep .55
}
array_fields() {
    edit_field 232,255 "$1"
    edit_field 440,282 "$2"
}
layer() {
    pick 580 547 57
    sleep 2
    point "$1,160"
    sleep .5
    point 328,384
    sleep .75
}
file_field() {
    point 615,335
    input $(printf 'BackSpace %.0s' {1..14}) "@$1"
}
resize() {
    move 841 486 .65
    xdotool mousedown 1
    sleep .18
    move 898 576 .74
    xdotool mouseup 1
    sleep 1.5
}
park() { move 895 520 .6; }

case ${1:?Choose the take number} in
    01|02|10|34) : ;;
    03)
        sleep 2.2
        resize
        sleep 1.5
        pick 457 453 271
        ;;
    04)
        sleep 4.1
        edit_field 231,254 64
        sleep .6
        edit_field 432,254 37
        sleep .55
        point 121,327
        ;;
    05)
        sleep .55
        pick 345 375 85
        sleep 2
        ;;
    06)
        sleep .6
        move 580 31 .42
        xdotool mousedown 3 sleep .32 mousemove 661 164 sleep .56 mousemove 675 192 sleep .56 mouseup 3
        ;;
    07)
        sleep 1.1
        pick 457 478 136
        edit_field 230,230 1
        edit_field 431,230 1
        point 120,327
        sleep .7
        ;;
    08)
        sleep .5
        pick 255 290 110
        move 219 244 .55
        ;;
    09)
        sleep .50
        point 219,244
        point 219,333 .50
        sleep .50
        point 241,333
        point 241,266 .47
        sleep .40
        point 265,266
        point 265,333 .43
        point 290,333
        sleep .50
        point 290,244,2 .50
        move 316 309 .45
        ;;
    11)
        sleep .5
        pick 181 193 218
        sleep 1
        box 204,233 302,344,2
        ;;
    12)
        sleep .65
        point 150,177
        input @FORK Return
        ;;
    13)
        sleep .6
        pick 181 194 270
        sleep .65
        box 204,233 302,344,2
        ;;
    14)
        sleep 2.1
        edit_field 232,255 20
        sleep 2.1
        edit_field 440,282 2
        move 124 327 .65
        ;;
    15)
        sleep .75
        point 124,327
        sleep 2
        ;;
    16)
        sleep 1.6
        pick 255 287 85
        sleep 1.2
        point 157,244 .56
        sleep .5
        point 834,210 .85
        ;;
    17)
        sleep .45
        pick 457 545 84 601 81
        sleep 1.0
        font_dialog
        font_fields 1.1 1.6
        ;;
    18)
        sleep .6
        pick 255 296 271
        move 254 188 .67
        ;;
    19)
        sleep .75
        point 254,188
        point 496,188 .68
        sleep 2.3
        point 496,188
        point 738,188 .65
        sleep 1.5
        move 756 157 .55
        ;;
    20)
        sleep .8
        font_dialog
        font_fields 1.9 2.6
        ;;
    21)
        sleep .6
        pick 255 285 244
        point 157,133 .65
        input '@GARDEN TOOL RACK' Return
        ;;
    22)
        sleep .55
        layer 312
        sleep 2.8
        pick 704 737 112
        ;;
    23)
        sleep 1.0
        pick 255 281 58
        point 157,399 .62
        point 157,421,2 .33
        ;;
    24)
        pick 181 194 270
        box 145,388 169,433,2
        array_fields 2 8
        point 124,327
        sleep 1.4
        ;;
    25)
        pick 255 287 85
        point 157,399 .55
        point 351,388 .52
        sleep .45
        pick 255 281 58
        point 181,388 .50
        point 254,354
        point 327,388,2
        sleep .65
        point 254,388
        point 254,344,2
        ;;
    26)
        sleep .45
        pick 181 194 270
        box 145,338 363,433,2
        array_fields 20 1
        point 124,327
        sleep 1.55
        ;;
    27)
        sleep .65
        font_dialog
        font_fields .85 1.25
        ;;
    28)
        pick 255 281 58
        point 351,422
        point 351,433 .20
        point 399,433
        point 399,422,2 .20
        pick 255 285 244
        point 326,455
        input '@4 IN CLEAR' Return
        move 445 447
        ;;
    29)
        point 641,388 .54
        input '@HEAD SPANS' Return
        point 641,410
        input '@BELOW RACK' Return
        layer 300
        pick 704 695 69
        pick 255 285 244
        point 665,133
        input '@TOP VIEW / IN' Return
        ;;
    30|31)
        sleep .8
        pick 345 375 244
        sleep 2
        point 312,160
        sleep .65
        point 328,384
        sleep 12
        ;;
    32)
        sleep .8
        pick 90 100 137 207 137
        sleep 1.5
        point 600,159
        input $(printf 'BackSpace %.0s' {1..8}) Return
        sleep 1.0
        file_field TOOLRACK
        sleep .7
        point 327,378
        for attempt in {1..16}; do
            [[ -s guest/TOOLRACK ]] && break
            sleep .4
        done
        test -s guest/TOOLRACK
        sleep 3.5
        ;;
    33)
        sleep .7
        pick 90 100 84 207 84
        sleep 1.0
        if [[ "${RACK_COLD_OPEN:-0}" != 1 ]]; then
            point 95,211
            sleep 2.0
        fi
        probe=$(magick import -window root -crop 1x1+137+99 -format '%[pixel:p{0,0}]' info:)
        if [[ "$probe" == 'srgb(0,0,0)' ]]; then
            point 295,187
            sleep .75
            point 191,212
            sleep .75
            point 600,159
            input $(printf 'BackSpace %.0s' {1..18}) Return
            sleep 1.2
        fi
        file_field TOOLRACK
        sleep .65
        point 327,378
        sleep 15
        park
        ;;
    *)
        printf 'Unknown take %s\n' "$1" >&2
        exit 2
        ;;
esac
