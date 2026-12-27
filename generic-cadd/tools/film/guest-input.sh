#!/bin/bash
set -euo pipefail
export DISPLAY=":$1"
shift
for arg in "$@"; do
    case "$arg" in
        :*) xdotool keydown "${arg#:}" sleep 0.070 keyup "${arg#:}";;
        @*) sleep "${arg#@}";;
        +*) xdotool type --delay 55 -- "${arg#+}"
            xdotool keydown Return sleep 0.070 keyup Return;;
        *) xdotool type --delay 70 -- "$arg";;
    esac
    sleep .29
done
