#!/usr/bin/env bash
# Launch and record a single pass from the private guest in the current directory.
set -euo pipefail
plan_tools=${PLAN_TOOLS:?Set PLAN_TOOLS to the plan/tools directory}
display=${1:?Supply the assigned display number}
shift
[[ $display =~ ^176[0-9]$ ]]
export DISPLAY=:$display
tools=$(cd "$(dirname "$0")" && pwd)
ui=$plan_tools/ui

"$tools/runtime/run-hidden" "$display" &
runner=$!
cleanup() {
    if [[ -n ${window:-} ]]; then
        wmctrl -ic "$(printf '0x%x' "$window")" 2>/dev/null || true
        for attempt in {1..12}; do
            warning=$(xdotool search --onlyvisible --name '^Quit DOSBox-X warning$' 2>/dev/null | tail -1) || true
            if [[ -n $warning ]]; then
                xdotool mousemove --window "$warning" 305 189 click 1 2>/dev/null || true
                break
            fi
            kill -0 "$runner" 2>/dev/null || break
            sleep .1
        done
    else
        kill -TERM "$runner" 2>/dev/null || true
    fi
    wait "$runner" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 143' TERM
for attempt in {1..60}; do
    window=$(xdotool search --onlyvisible --name '^DOSBox-X' 2>/dev/null | tail -1) || true
    if [[ -n $window ]]; then break; fi
    kill -0 "$runner"
    sleep .2
done
[[ -n $window ]]
sleep 7
xdotool windowactivate --sync "$window"
xdotool mousemove --window "$window" 320 240 click 1
sleep .35
"$ui" click 622 12
"$ui" click 506 76
"$ui" shot setup.png
python3 - <<'PY'
from PIL import Image
with Image.open("setup.png") as image:
    if image.convert("RGB").getpixel((400, 435)) != (255, 255, 255):
        raise SystemExit("Maximize the editor and plan before recording")
PY
open_plan() {
    "$ui" key alt+f Down Return
    "$ui" type "$1"
    "$ui" key Return
    sleep .8
}
if [[ ${1:-} == --export ]]; then
    open_plan 'C:\FILM\SUMMER.PL1'
    export UI=$ui
    "$tools/export.sh" plan
    "$tools/take.py" --rehearse --from overview --through overview
    "$tools/export.sh" overview
    "$ui" key alt+f Down Down Return
    "$tools/export.sh" materials
elif [[ ${1:-} == --proof ]]; then
    mkdir -p native-proof
    open_plan 'C:\FILM\PREV.PL1'
    "$ui" shot native-proof/SUMMER.PB1.png
    "$ui" key alt+f Down Down Return
    open_plan 'C:\FILM\SUMMER.PL1'
    "$ui" shot native-proof/SUMMER.PL1.png
    "$ui" key alt+o Down Down Down Right Return
    sleep .6
    "$ui" shot native-proof/SUMMER.MT1.png
else
    if [[ -f retail-guest/FILM/STAGE.PL1 ]]; then
        open_plan 'C:\FILM\STAGE.PL1'
        "$ui" shot checkpoint-opened.png
    fi
    "$tools/capture.sh" "$@"
fi
