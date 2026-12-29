#!/usr/bin/env bash
# Source after setting D to the display number passed to start.sh.
export DISPLAY=:${D:?set D to the job display number}
work=${POWER_CADD_WORK:-$HOME/tmp/oc-try-power-cadd}
W=$(xdotool search --onlyvisible --name DOSBox | tail -n 1)
if [[ -z $W ]]; then
    echo "DOSBox-X window unavailable on $DISPLAY" >&2
    return 1
fi
shot() { import -window "$W" "${2:-$work/shots}/$1.png"; }
at()   { xdotool mousemove --window "$W" "$1" "$2"; sleep .1; }
clk()  { at "$1" "$2"; xdotool mousedown "${3:-1}"; sleep .12; xdotool mouseup "${3:-1}"; sleep .20; }
key()  { xdotool key --delay 90 "$@"; sleep .22; }
txt()  { xdotool type --delay 40 -- "$1"; sleep .22; }

main_menu() {
    key Escape Escape
    sleep .35
}
new_drawing() {
    main_menu
    clk 558 311
    sleep .7
    clk 558 11
    sleep .85
    main_menu
    local content
    content=$(import -window "$W" png:- | convert png:- -crop 520x465+3+3 -threshold 1% -format '%[fx:mean]' info:)
    if [[ $content != 0 ]]; then
        echo "Canvas is not empty. Inspect the window and retry NEW DRAWING." >&2
        return 1
    fi
}
save_drawing() {
    local filename=${1:?supply an unused DOS 8.3 file name, including .DWG}
    main_menu
    clk 558 311
    sleep .7
    clk 558 53
    sleep .75
    clk 45 26
    txt "$filename"
    key Return
    clk 300 413
    sleep .9
}
get_drawing_dialog() {
    main_menu
    clk 558 311
    sleep .7
    clk 558 28
    sleep .75
}
get_drawing_row() {
    local row=${1:?supply the Y coordinate of the file in the open GET DRAWING dialog}
    clk 45 "$row"
    clk 300 413
    sleep .9
    main_menu
}
