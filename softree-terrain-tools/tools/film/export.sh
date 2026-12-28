#!/usr/bin/env bash
# Cold-reopen the distributed drawing, then print it and save and retrieve its layout.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
plan=${1:?Usage: bash export.sh PLAN_DIR PRIVATE_TAKE_DIR :ASSIGNED_DISPLAY DRAWING_DIR}
take=${2:?Give a new take directory}
display=${3:?Give your assigned hidden display}
drawing=${4:?Give the directory holding LANE.TER and LANE.TLT}
bash "$plan/prepare.sh" "$take"
cp -- "$drawing/LANE.TER" "$drawing/LANE.TLT" "$take/C/FILM/"
export DISPLAY="$display"
bash "$plan/start.sh" "$take" "$DISPLAY" &
launcher=$!
cleanup() {
    kill "$launcher" 2>/dev/null || true
    wait "$launcher" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM
sleep 7
python3 "$here/record.py" "$take/shots" clean
drive() { bash "$plan/drive.sh" "$@"; }

drive key alt+f
drive key Down Down Down Down Down Down Down Down Down Return
sleep .6
drive key alt+n
sleep .5
drive key Return
sleep .7
drive type 'C:\FILM\LANE.PS'
drive key Return
sleep .9
test -s "$take/C/FILM/LANE.PS"

drive key alt+f
drive key Down Down Down Down Down Down Down Return
sleep .5
drive type 'C:\FILM\LANE.ILT'
drive key Return
sleep .5
drive key Return
sleep .4
test -s "$take/C/FILM/LANE.ILT"

drive key alt+v Return Home shift+End
drive type '1500'
drive key Return
sleep .5
drive shot "$take/shots/before-layout.png"
drive key alt+f
drive key Down Down Down Down Down Down Return
sleep .5
drive type 'C:\FILM\LANE.ILT'
drive key Return
sleep .8
drive shot "$take/shots/layout-applied.png"
