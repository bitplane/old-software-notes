#!/bin/bash
set -euo pipefail
xdotool mousemove "$1" 30 sleep .1 mousedown 3 sleep .18 mousemove "$2" "$3" sleep .18
if [[ $# == 5 ]]; then xdotool mousemove "$4" "$5" sleep .18; fi
xdotool mouseup 3 sleep .3
