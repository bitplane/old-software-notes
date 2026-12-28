#!/bin/bash
# type.sh "text"
. "$(dirname "$0")/env.sh"
xdotool type --delay 60 -- "$1"; sleep 0.3
