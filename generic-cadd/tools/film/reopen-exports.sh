#!/bin/bash
# Screenshots of the drawing interchange files loaded by Generic CADD itself.
set -euo pipefail
if [[ $# != 2 || ! $1 =~ ^[0-9]+$ || $1 -lt 2 ]]; then
    echo 'Usage: reopen-exports.sh HIDDEN_DISPLAY PICTURES_DIRECTORY' >&2
    exit 2
fi
display="$1"
pictures=$(realpath -m -- "$2")
scripts=$(cd -- "$(dirname -- "$0")" && pwd)
mkdir -p -- "$pictures"
cd -- "$scripts"

press() {
    ./guest-input.sh "$display" "$@"
}

frame() {
    local name="$1" cue="$2"
    ./drive.py "$display" "$cue" --key-delay 55 --pause .24
    DISPLAY=":$display" import -window root -crop 1280x960+0+0 +repage "$pictures/$name.png"
}

press dxy dl '+C:\WORK\PULLJIG.DWG' @1
frame PULLJIG.DWG reopen:6-11
press dxy lox '+C:\WORK\PULLJIG.DXF' @4
frame PULLJIG.DXF reopen:6-11
press dxy lb '+C:\WORK\PULLJIG.MCR' @2
frame PULLJIG.MCR reopen:7-11
