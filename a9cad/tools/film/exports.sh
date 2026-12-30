#!/usr/bin/env bash
# After filming, with the finished drawing open. Run inside the workshop box.
set -euo pipefail
export DISPLAY=:1540
work=~/work/a9cad
target='C:\drawings\bell-rope-guide-plate'
click() {
    xdotool mousemove "$1" "$2" sleep .14 click 1 sleep .23
}
name() {
    xdotool key alt+n Home shift+End
    xdotool type --delay 30 "$1"
    xdotool key Return
    sleep 1.15
}
zoom() {
    click 332 66
    sleep .5
}
case "${1:-}" in
    dxf)
        click 32 38
        click 68 116
        sleep .6
        click 311 247
        xdotool key Home Down Return
        name "$target.dxf"
        ;;
    emf)
        click 32 38
        click 77 135
        sleep .6
        name "$target.emf"
        ;;
    open)
        type=${2:?Give the dwg or dxf extension}
        case "$type" in dwg|dxf) ;; *) exit 2 ;; esac
        click 32 38
        click 62 79
        sleep .6
        name "$target.$type"
        zoom
        click 420 66
        xdotool mousemove 835 66
        sleep .4
        import -window root "$work/reopened-$type.png"
        ;;
    *) echo "Usage: $0 dxf|emf|open dwg|open dxf" >&2; exit 2 ;;
esac
