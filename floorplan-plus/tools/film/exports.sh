#!/usr/bin/env bash
# Run in tools/box with the saved drawing open and the mouse already captured.
# The Windows Apple LaserWriter driver is attached to FILE: in WIN.INI.
set -euo pipefail
source "$(dirname "$0")/drive.sh"
name=${FP_NAME:-SEEDROOM}

export_drawing() {
    key alt+f t "$1"
    sleep .8
    key Return
    sleep .8
    type_text "C:\\T\\$name.$2"
    key Return
    sleep 1.2
    test -s "$FP_WORK/c/T/$name.$2"
}

export_drawing d DXF
export_drawing m WMF
export_drawing e CSV
export_drawing l TXT
key alt+f p
sleep .8
key Return
sleep 1.4
type_text "C:\\T\\$name.PS"
key Return
sleep 2.0
test -s "$FP_WORK/c/T/$name.PS"
