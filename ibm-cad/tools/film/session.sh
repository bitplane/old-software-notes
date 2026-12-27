#!/usr/bin/env bash
# Run one private DOSBox-X session under the assigned Xvfb.
set -euo pipefail
mode=${1:?layout, details or preview}
display_num=${2:?assigned hidden display number}
workshop=${3:?workshop directory}
work_dir=$PWD
tools_dir=$(dirname "$(readlink -f "$0")")
case $display_num in 109[0-9]) ;; *) exit 2 ;; esac
case $mode in layout|details|preview) ;; *) exit 2 ;; esac
run_dir=$work_dir/$mode
mkdir "$run_dir"
plan_dir=$workshop/programs/ibm-cad/new/film/plan
cp "$workshop/programs/ibm-cad/original/ibmcad.zip" "$run_dir/"
cp "$plan_dir/tools/dosbox.conf" "$run_dir/"
cd "$run_dir"
python3 "$plan_dir/tools/prepare-dos.py" ibmcad.zip guest
mkdir -p guest/IBMCAD/{HPGL,IMAGES}
if [[ $mode == preview ]]; then
    cp "$work_dir/details/guest/IBMCAD/DRAWINGS/BOOTJACK.DWG" guest/IBMCAD/DRAWINGS/
    sed -i '$s/$/ C:\\IBMCAD\\DRAWINGS\\BOOTJACK.DWG/' dosbox.conf
fi
source "$workshop/shared/tools/hidden-display.sh"
if xdpyinfo -display ":$display_num" >/dev/null 2>&1; then
    printf 'Display :%s is already in use.\n' "$display_num" >&2
    exit 1
fi
Xvfb ":$display_num" -screen 0 640x480x24 -nolisten tcp -extension GLX >xvfb.log 2>&1 &
xvfb_pid=$!
dosbox_pid=
cleanup() {
    if [[ -n $dosbox_pid ]]; then
        # DOSBox-X can put up a quit prompt when signalled during a DOS program.
        # The archived media is outside this private guest tree.
        kill -KILL "$dosbox_pid" 2>/dev/null || true
        wait "$dosbox_pid" 2>/dev/null || true
    fi
    kill "$xvfb_pid" 2>/dev/null || true
    wait "$xvfb_pid" 2>/dev/null || true
}
trap cleanup EXIT
export DISPLAY=:$display_num SDL_MOUSE_RELATIVE_MODE_WARP=1
hidden_ready "$display_num"
kill -0 "$xvfb_pid"

dosbox-x -conf dosbox.conf -nomenu -exit >dosbox.log 2>&1 &
dosbox_pid=$!
for _ in {1..50}; do
    if xdotool search --class dosbox-x >/dev/null; then break; fi
    sleep .1
done
sleep 1.7
xdotool key space
sleep 1.35
xdotool search --class dosbox-x windowmove %@ 0 0
xdotool mousemove 305 243 mousedown 1 sleep .15 mouseup 1 sleep .4
xdotool mousemove_relative -- -75 0 sleep .15

if [[ $mode == details ]]; then
    python3 "$tools_dir/play.py" layout --quick --timing preparation.jsonl
fi
python3 "$tools_dir/record.py" "$mode"
if [[ $mode == details ]]; then
    test -s guest/IBMCAD/DRAWINGS/BOOTJACK.DWG
    test -s guest/IBMCAD/HPGL/HPGL.000
    python3 "$tools_dir/play.py" export --quick
    test -s guest/IBMCAD/IMAGES/BOOTJACK.TIF
fi
