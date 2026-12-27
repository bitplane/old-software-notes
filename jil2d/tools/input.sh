#!/usr/bin/env bash
set -euo pipefail
number=${JIL_DISPLAY:?Set JIL_DISPLAY to the assigned hidden display number}
[[ $number =~ ^[0-9]+$ ]] && ((10#$number >= 661)) || exit 2
export DISPLAY=:$number
export XAUTHORITY=${JIL_STATE:?Set JIL_STATE to the launcher session directory}/display-$number.auth
shots=${JIL_SHOTS:-shots}
window=$(timeout 2s xdotool search --onlyvisible --name '^Hatari' | head -1)
timeout 2s xdotool windowfocus "$window"
for action in "$@"; do
    IFS=: read -r kind value <<<"$action"
    read -r -a points <<<"${value//,/ }"
    case $kind in
        m|c|d)
            timeout 2s xdotool mousemove "${points[@]}"
            sleep .25
            if [[ $kind == c ]]; then
                timeout 2s xdotool mousedown 1 sleep .085 mouseup 1
            fi
            if [[ $kind == d ]]; then
                timeout 2s xdotool click --repeat 2 --delay 100 1
            fi ;;
        down) timeout 2s xdotool mousedown "${value:-1}" ;;
        up) timeout 2s xdotool mouseup "${value:-1}" ;;
        k) timeout 4s xdotool key --delay 100 "${points[@]}" ;;
        t) timeout 10s xdotool type --clearmodifiers --delay 95 "$value" ;;
        s)
            mkdir -p "$shots"
            timeout 3s import -window root "$shots/$value.png" ;;
        w)
            timeout 15s sleep "$value"
            timeout 2s xdotool getwindowname "$window" >/dev/null ;;
        *) exit 2 ;;
    esac
    sleep .12
done
