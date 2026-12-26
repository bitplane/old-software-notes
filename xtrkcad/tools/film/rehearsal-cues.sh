#!/usr/bin/env bash
set -euo pipefail

# Run one cue at a time on the private 1280x900 Xvfb display.
number=${XTRK_DISPLAY:?set XTRK_DISPLAY to the assigned display number without the colon}
[[ "$number" =~ ^[0-9]{3,4}$ && "$number" -ge 661 ]] || exit 1
export DISPLAY=:$number
export XAUTHORITY=${XTRK_AUTHORITY:?set XTRK_AUTHORITY to runtime/Xauthority}
[[ -r "$XAUTHORITY" ]] || exit 1
timeout 2 xdpyinfo >/dev/null
beat=${XTRK_BEAT:-.35}

pause() { sleep "$beat"; }
key() { xdotool key --clearmodifiers "$@"; pause; }
click() { xdotool mousemove "$1" "$2" click 1; pause; }
drag() {
    xdotool mousemove "$1" "$2" mousedown 1 sleep .18 mousemove "$3" "$4"
    pause
    xdotool mouseup 1
    pause
}
type_text() { xdotool type --clearmodifiers --delay 45 -- "$1"; pause; }
field() {
    click "$1" "$2"
    key Home shift+End
    type_text "$3"
}
file_name() {
    key Home shift+End
    type_text "$1"
    key Return
}
label() {
    key ctrl+shift+x
    click "$1" "$2"
    type_text "$3"
    click "$4" 832
    click "$1" "$2"
    key Return
}

case "${1:?supply a cue from steps.md}" in
    window)
        for ((attempt = 0; attempt < 90; attempt++)); do
            windows=$(wmctrl -l)
            if [[ "$windows" == *'About XTrkCad'* && "$windows" == *'XTrkCad Map'* ]]; then
                break
            fi
            sleep 1
        done
        [[ "$windows" == *'XTrkCad(1.1.2)'* ]] || { echo 'XTrkCad did not start' >&2; exit 1; }
        if wmctrl -l | rg -q 'XTrkCad Map'; then
            wmctrl -c 'XTrkCad Map'
            sleep .7
        fi
        if wmctrl -l | rg -q 'About XTrkCad'; then
            wmctrl -a 'About XTrkCad'
            pause
            click 659 511
        fi
        if wmctrl -l | rg -q 'About XTrkCad|XTrkCad Map'; then
            echo 'Startup dialogs are still open' >&2
            exit 1
        fi
        wmctrl -r 'XTrkCad(1.1.2)' -e 0,24,26,1198,818
        pause
        main_id=$(wmctrl -l | awk '/XTrkCad\(1\.1\.2\)/ {print $1; exit}')
        geometry=$(xwininfo -id "$main_id")
        for requirement in 'X:  24' 'Y:  26' 'Width: 1198' 'Height: 818'; do
            [[ "$geometry" == *"$requirement"* ]] || { echo "$geometry" >&2; exit 1; }
        done
        ;;
    02-setup)
        key ctrl+alt+s
        field 682 391 'Creamery runaround'
        field 683 418 'N scale - 72 x 14 in bench'
        click 847 366
        ;;
    02-grid)
        key ctrl+alt+g
        field 513 460 12
        field 501 488 12
        field 605 460 12
        field 593 488 24
        click 497 512
        click 587 512
        click 822 438
        ;;
    03-library)
        key ctrl+f
        click 837 456
        file_name 'C:\XTRK\params\pecon55.xtp'
        click 497 569
        click 835 387
        ;;
    04-leads)
        key ctrl+g
        drag 166 521 334 521
        key ctrl+g
        drag 838 521 1006 521
        ;;
    05-west)
        key ctrl+t
        click 585 300
        drag 334 519 334 523
        key Return
        ;;
    06-east)
        key ctrl+t
        wmctrl -r 'Turnout Selection' -e 0,410,248,-1,-1
        pause
        click 555 283
        drag 838 523 838 519
        key Return
        ;;
    07-main)
        key ctrl+j
        click 397 523
        click 774 523
        ;;
    08-bypass)
        key ctrl+g
        drag 502 503 670 503
        ;;
    09-west-join)
        key ctrl+j
        click 396 515
        drag 514 503 520 503
        ;;
    10-east-join)
        key ctrl+j
        click 776 515
        drag 659 503 652 503
        ;;
    11-curve)
        click 465 506
        ;;
    11-lead)
        click 230 521
        ;;
    11-route)
        key ctrl+e
        xdotool mousemove 230 521 click --repeat 2 --delay 95 1
        pause
        ;;
    11-clear)
        key Escape
        ;;
    12-boxes)
        click 838 57
        key Down Return
        key ctrl+shift+d
        wmctrl -r 'XTrkCad Draw' -e 0,420,324,-1,-1
        pause
        click 598 333
        click 551 357
        click 487 411
        drag 154 425 1018 593
        drag 490 545 682 581
        ;;
    12-dock)
        click 430 333
        drag 526 545 526 530
        drag 526 530 646 530
        drag 646 530 646 545
        click 774 334
        ;;
    13-font)
        key ctrl+alt+f
        click 224 182
        field 330 164 72
        click 405 154
        ;;
    13-labels)
        label 551 568 'CREAMERY' 386
        label 531 490 'ENGINE BYPASS' 386
        label 208 501 'LEFT LEAD' 386
        label 883 501 'RIGHT LEAD' 386
        label 165 580 '72 x 14 IN BENCH' 386
        label 438 463 'CREAMERY RUNAROUND' 463
        key ctrl+l
        ;;
    14-save)
        key ctrl+a
        file_name 'C:\work\'"${2:-CREAMERY.XTC}"
        ;;
    14-open)
        key ctrl+o
        file_name 'C:\work\'"${2:-CREAMERY.XTC}"
        ;;
    *)
        echo "Unknown cue: $1" >&2
        exit 1
        ;;
esac
