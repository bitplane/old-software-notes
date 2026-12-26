# Source from the test workspace with DISPLAY and XAUTHORITY set.
menu() { tools/menu.sh "$@"; }
input() { tools/input.py "$@"; }
request_name() {
    local name=$1
    input 570,335,1 $(printf 'BackSpace %.0s' {1..14}) "@$name" 326,379,1
    sleep 1
}
open_drawing() { menu 90 100 84 207 84; sleep .8; request_name "$1"; }
save_drawing() { menu 90 100 137 207 137; sleep .8; request_name "$1"; }
tool() { menu 255 278 "$1"; }
drag() {
    xdotool mousemove "$1" "$2" sleep .15 mousedown 1 sleep .12 mousemove "$3" "$4" sleep .15 mouseup 1 sleep .25
}
