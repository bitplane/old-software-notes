#!/usr/bin/env bash
set -euo pipefail
[[ ${DISPLAY:-} =~ ^:([0-9]{3,5})$ ]] && (( 10#${BASH_REMATCH[1]} >= 661 )) || exit 2
[[ -f ${XAUTHORITY:-} ]] || exit 2
win=$(timeout 2 xdotool search --name '^Cascade DRAW - DOSBox-X' | tail -1)
timeout 2 xdotool windowmove "$win" 0 0
timeout 2 xdotool windowfocus --sync "$win"
case "$1" in
    shot)
        [[ $2 =~ ^[A-Za-z0-9_-]+$ ]] || exit 2
        mkdir -p shots
        timeout 5 import -window "$win" -resize 720x540\> -depth 8 -strip "shots/$2.png"
        ;;
    keys)
        shift
        for key in "$@"; do
            timeout 2 xdotool keydown "$key"
            sleep .085
            timeout 2 xdotool keyup "$key"
            sleep .065
        done
        ;;
    *) exit 2 ;;
esac
