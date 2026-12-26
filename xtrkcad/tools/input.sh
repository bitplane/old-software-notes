#!/usr/bin/env bash
set -euo pipefail
[[ "${XTRK_DISPLAY:-}" =~ ^[0-9]{3,4}$ && "$XTRK_DISPLAY" -ge 661 ]] || {
    echo "Set XTRK_DISPLAY to the assigned hidden display number" >&2
    exit 1
}
export DISPLAY=:${XTRK_DISPLAY:?set XTRK_DISPLAY to the hidden display number}
export XAUTHORITY=${XTRK_AUTHORITY:?set XTRK_AUTHORITY to the job display authority file}
timeout 2 xdpyinfo >/dev/null
case ${1:?click, right, drag, key, type, or shot} in
  click) xdotool mousemove "$2" "$3" click 1 ;;
  right) xdotool mousemove "$2" "$3" click 3 ;;
  drag) xdotool mousemove "$2" "$3" mousedown 1 sleep .1 mousemove "$4" "$5" sleep .1 mouseup 1 ;;
  key) shift; xdotool key --clearmodifiers "$@" ;;
  type) shift; xdotool type --clearmodifiers -- "$*" ;;
  shot) import -window root "$2" ;;
  *) exit 2 ;;
esac
