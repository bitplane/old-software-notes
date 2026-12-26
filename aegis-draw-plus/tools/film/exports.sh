#!/usr/bin/env bash
# Run from a private Amiga setup with the finished drawing loaded and both layers visible.
set -euo pipefail
: "${DISPLAY:?Set the assigned hidden display}"
[[ "$DISPLAY" =~ ^:87[0-9]$ && "${XAUTHORITY:-}" == "$PWD/run/Xauthority-${DISPLAY#:}" ]]
source tools/cad-ui.sh

save_as() {
    xdotool mousemove 90 30 mousedown 3 sleep .3 mousemove 103 137 sleep .4 \
        mousemove 208 137 sleep .32 mousemove 209 "$1" sleep .4 mouseup 3
    sleep 1.55
}

file() {
    input 550,335,1 $(printf 'BackSpace %.0s' {1..16}) "@$1" 326,378,1
}

wait_for() {
    local filename=$1 kind=${2:-file} trailer=${3:-}
    for ((attempt=0; attempt<45; attempt++)); do
        if [[ -s "guest/$filename" ]]; then
            case $kind in
                iff|plot) python3 -I tools/export_complete.py "$kind" "guest/$filename" && return ;;
                trailer) tail -n 1 "guest/$filename" | cmp -s - <(printf '%s\n' "$trailer") && return ;;
                file) return ;;
            esac
        fi
        sleep 1
    done
    printf 'Export incomplete: %s\n' "$filename" >&2
    return 1
}

case ${1:?Choose part, list, bitmap, colors, plot, epson, pixy, dmp or settings} in
    part)
        save_as 164
        input 301,162,1 326,378,1
        sleep 1.5
        # On the supplied startup settings, Parts starts at an empty floppy drive.
        input 295,187,1
        sleep .8
        input 191,212,1
        sleep .7
        input 600,159,1 $(printf 'BackSpace %.0s' {1..16}) Return
        sleep 1.3
        file FORK.part
        wait_for FORK.part
        ;;
    list)
        save_as 270
        file TOOLRACK.LST
        wait_for TOOLRACK.LST
        ;;
    bitmap)
        save_as 191
        file TOOLRACK
        wait_for TOOLRACK.hpic iff
        ;;
    colors)
        save_as 217
        file TOOLRACK
        wait_for TOOLRACK.hcol
        ;;
    plot|epson|pixy|dmp)
        case $1 in
            plot) driver='HP 7475A'; filename=TOOLRACK.HPGL; trailer='SP;PU;' ;;
            epson) driver='Epson HI80'; filename=TOOLRACK.epson; trailer=DF ;;
            pixy) driver='Mannesmann PIXY 3'; filename=TOOLRACK.pixy; trailer=H ;;
            dmp) driver='HI DMP 52 MP'; filename=TOOLRACK.dmp; trailer=UH ;;
        esac
        menu 90 103 217
        sleep 1.5
        file "$driver"
        sleep 2.5
        save_as 244
        input 342,212,1
        sleep 1.5
        file "$filename"
        wait_for "$filename" trailer "$trailer"
        ;;
    settings)
        save_as 297
        file TOOLRACK.SET
        wait_for TOOLRACK.SET
        ;;
    *) exit 2 ;;
esac
