#!/usr/bin/env bash
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
export DISPLAY=${FILM_DISPLAY:?Set FILM_DISPLAY to the private FS-UAE display}
ui() { python3 "$here/point.py" "$@"; }
key() { xdotool key --delay 85 "$@"; sleep .15; }
type_text() { xdotool type --delay "${FILM_KEY_DELAY:-38}" -- "$1"; sleep .16; }
cmd() { type_text "$1 "; }
num() { type_text "$1"; key Return; }
pos() { key Return; type_text "$1"; sleep .35; key Return; sleep .30; }
end() { key semicolon; }
menu() { ui "go:$1,109" down:3 wait:.37 "go:$2,$3" up:3 wait:.35; }
layer() { ui click:153,209 go:530,748; cmd "EDITLAYER $1"; num "$2"; }
left_view() { ui go:530,695; }

begin() {
    ui click:378,421
    num Cradle
    ui click:378,457
    num Sheet
}

view() {
    cmd 'EDITVIEW DEFVIEW CVIEWSCL'
    num "$1"
    cmd CVIEWGCP
    ui "click:$2" "go:$3"
    pos "$4"; pos "$5"; pos "$6"
}

face() {
    cmd 'INSERT FACE'
    for pt in "$@"; do pos "$pt"; done
    if [[ $# -eq 3 ]]; then end; fi
}

pen() {
    menu 435 500 219
    ui "click:$1,392" "click:$2,548" click:645,675 go:530,700
}

label() {
    cmd TEXTLOC
    type_text "$1"; key ctrl+Return; sleep .28; pos "$2"
}

text_style() {
    cmd 'INSERT TEXT TEXTHEI'
    sleep .65
    num "$1"
    sleep .4
    cmd TEXTWID
    sleep .65
    num "$2"
    sleep .4
    cmd TEXTCENT
}

hidden_settings() {
    layer SELLAYERT 2
    menu 435 500 311
    ui click:640,453 click:640,523 click:743,560 click:777,560 click:550,599
    left_view
}

if [[ ${BASH_SOURCE[0]} != "$0" ]]; then return; fi

case ${1:-} in
    setup) begin ;;
    params)
        ui go:600,492 wait:.85 go:460,530 wait:.85 go:382,662 wait:.8 click:382,662 go:680,540 ;;
    front)
        view 0.34 414,490 680,540 7.3,6.4 0.6,2 14.8,19.3 ;;
    iso)
        view 0.28 570,524 950,540 24.4,9.3 15.1,2 29.1,19.3 ;;
    plane)
        ui click:254,210
        menu 744 771 148
        left_view ;;
    edge)
        ui click:153,139 click:204,254 go:530,695
        pos -18,0,0; pos 18,0,0 ;;
    shoulder)
        pos 18,16,0; pos 12,16,0; pos 0,4,0 ;;
    close)
        pos -12,16,0; pos -18,16,0; pos -18,0,0
        end ;;
    project)
        ui go:302,198 click:307,139 wait:.75
        ui flag:307,325,1
        ui click:152,441 wait:.5
        num 3
        ui flag:254,441,1 click:203,556 go:530,695
        end ;;
    first-cap)
        face -18,0,0 0,4,0 18,0,0 ;;
    second-cap)
        face -18,0,0 -18,16,0 -12,16,0 0,4,0 ;;
    caps)
        face 0,4,0 12,16,0 18,16,0 18,0,0
        face -18,0,3 18,0,3 0,4,3
        face -18,0,3 0,4,3 -12,16,3 -18,16,3
        face 0,4,3 18,0,3 18,16,3 12,16,3 ;;
    copy-tool)
        ui go:302,198 click:307,139 wait:.5 click:307,254 wait:.4
        ui click:203,442 flag:305,441,0 click:203,555 go:530,690
        end ;;
    copy)
        pos 0,0,0; pos 0,0,22; end
        ui go:315,706 ;;
    skid-boxes)
        layer SELLAYER 1
        cmd 'INSERT BOX'
        for pt in -15,-3,-2 -11,0,-2 11,-3,-2 15,0,-2; do pos "$pt"; done ;;
    skid-project)
        cmd 'TRANSFORM PROJECT PROJDEPTH'
        num 29
        ui flag:254,441,1 click:203,556 go:530,730
        end ;;
    skid-caps)
        face -15,-3,-2 -15,0,-2 -11,0,-2 -11,-3,-2
        face 11,-3,-2 11,0,-2 15,0,-2 15,-3,-2
        face -15,-3,27 -11,-3,27 -11,0,27 -15,0,27
        face 11,-3,27 15,-3,27 15,0,27 11,0,27 ;;
    wire) layer LAYERON 0; ui go:308,705 ;;
    hidden-settings) hidden_settings ;;
    hide)
        cmd 'EDITVIEW HIDEFACE'
        sleep 2
        ui go:317,710 ;;
    paper)
        layer SELLAYER 2
        ui click:254,210
        layer SELLAYERT 3
        menu 435 550 384
        ui click:670,444 go:530,700 ;;
    circle)
        pen 567 644
        cmd 'INSERT CIRCLE CIRRAD'
        num 4.08
        pos 7.3,13.52999 ;;
    deck)
        cmd 'INSERT LINE'
        pos 0.92,5.38; pos 13.85,5.38; end ;;
    labels)
        pen 338 491
        text_style 4.7 3.9
        label '24 CM DIA.' 7.3,13.28
        label '12 CM DECK CLEARANCE' 7.3,4.18 ;;
    title)
        left_view
        text_style 4.7 3.9
        label 'END VIEW' 7.3,2.9
        label ISOMETRIC 21.95,2.9
        text_style 6 4.8
        label 'CREAM CAN CRADLE' 14.85,19.0
        menu 514 549 129
        menu 514 549 148
        menu 514 549 166
        ui go:310,707 click:153,174 ;;
    measure)
        ui go:459,614 wait:1.6 go:615,614 wait:1.6 go:537,647 wait:1.8 go:537,756 wait:2 go:308,786 ;;
    reveal)
        ui go:850,720 wait:1.6 go:975,660 wait:1.5 go:1108,817 wait:1.5 go:312,696 ;;
    open-shot)
        ui go:456,632 wait:1.4 go:614,632 wait:1.4 go:534,669 wait:1.8 go:535,753 wait:1.5 go:311,701 ;;
    save)
        menu 333 420 129
        sleep .55
        ui click:842,506
        sleep .65 ;;
    *) echo "Unknown stage: ${1:-}" >&2; exit 2 ;;
esac
