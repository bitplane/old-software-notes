#!/usr/bin/env bash
set -euo pipefail
ui="$WORK/tools/ui.sh"
export DISPLAY=:$DISP
export CUPS_SERVER="$(cat "$WORK/work/cups-dir")/sock"
dest="$WORK/rehearsal"
mkdir -p "$dest"
click() { "$ui" click "$@"; }
key() { "$ui" key "$@"; }
shot() { "$ui" shot "rehearse-$1"; }
drag() {
    local x=$1 start=$2 end=$3 step=$4 y
    xdotool mousemove "$x" "$start" mousedown 1
    sleep .15
    for (( y=start-step; y>=end; y-=step )); do
        xdotool mousemove "$x" "$y"
        sleep .08
    done
    xdotool mouseup 1
    sleep .44
}
click 510 223
sleep 2
click 245 430
click 325 490
key Prior Up Up Return
click 325 517
key Up Up Return
click 473 285
click 539 496
key Down Down Down Down Return
click 539 517
key Down Down Down Down Down Down Down Down Return
shot patch
click 473 330
shot bellows
click 166 103
sleep .6
shot print-setup
click 638 434
click 596 518
click 150 78
shot pocket-portrait
click 468 45
click 638 466
click 596 518
click 514 45
shot pocket-confirm
click 415 446
sleep .6
"$WORK/tools/cups.sh" get "$dest/POCKET.PS"
click 55 78
click 514 45
shot apron-initial
click 514 446
click 447 375
click 231 45
drag 490 335 295 4
click 860 500
click 550 633
drag 550 633 513 8
click 90 515
shot layout
click 514 45
shot apron-confirm
click 415 446
sleep .6
"$WORK/tools/cups.sh" get "$dest/APRON.PS"
click 248 78
shot stylesheet
click 514 45
shot style-confirm
click 415 446
sleep .6
"$WORK/tools/cups.sh" get "$dest/STYLE.PS"
click 567 45
lpstat -W completed -o Paper
rg -a '^%%Pages: [0-9]+$' "$dest/"*.PS
