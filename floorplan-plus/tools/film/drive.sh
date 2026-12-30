#!/usr/bin/env bash
# Source in the workshop box. Positions are pixels in the 640 by 480 guest.
# Capture the mouse, then use home_pointer once to establish its origin.
export DISPLAY=:${FP_DISPLAY:-1510}
case $DISPLAY in :151[0-9]) ;; *) return 2 ;; esac
FP_WORK=${FP_WORK:-~/work/floorplan-plus}
pointer_file=$FP_WORK/pointer

guest_window() {
    xdotool search --onlyvisible --class dosbox-x | head -1
}

shot() {
    import -window "$(guest_window)" "$FP_WORK/$1.png"
}

key() {
    xdotool key --clearmodifiers --delay 160 "$@"
    sleep .30
}

type_text() {
    xdotool type --clearmodifiers --delay 55 -- "$1"
    sleep .25
}

btn() {
    xdotool mousedown "${1:-1}"
    sleep .075
    xdotool mouseup "${1:-1}"
    sleep .28
}

rel() {
    local x=$1 y=$2 dx dy
    while (( x != 0 || y != 0 )); do
        dx=$((x > 16 ? 16 : x < -16 ? -16 : x))
        dy=$((y > 16 ? 16 : y < -16 ? -16 : y))
        xdotool mousemove_relative -- "$dx" "$dy"
        x=$((x-dx))
        y=$((y-dy))
        sleep .025
    done
    sleep .12
}

home_pointer() {
    rel -720 -600
    printf '0 0\n' > "$pointer_file"
}

point() {
    # The Windows mouse driver moves two screen pixels per relative count.
    local x y target_x=$(($1/2)) target_y=$(($2/2))
    read -r x y < "$pointer_file"
    rel "$((target_x-x))" "$((target_y-y))"
    printf '%s %s\n' "$target_x" "$target_y" > "$pointer_file"
}

click() {
    point "$1" "$2"
    btn "${3:-1}"
}

double_click() {
    point "$1" "$2"
    xdotool click --repeat 2 --delay 100 1
    sleep .30
}

capture_mouse() {
    local w
    w=$(guest_window)
    xdotool windowfocus "$w" mousemove --window "$w" 320 240 click 1
    sleep .35
    : > "$pointer_file"
    home_pointer
}
