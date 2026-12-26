#!/usr/bin/env bash
# Drive an already running PD CADD on a checked hidden display.
set -euo pipefail
n=${1:?Give a hidden display number}
[[ $n =~ ^[0-9]{3,5}$ ]] && (( 10#$n >= 661 ))
shift
export DISPLAY=:$n
w=$(xdotool search --onlyvisible --name '^PD CADD - DOSBox-X' | tail -1)
xdotool windowmove "$w" 0 0 windowfocus "$w"
for action; do
    case $action in
        k:*) read -r -a keys <<< "${action#k:}"; xdotool key --delay 85 "${keys[@]}" ;;
        t:*) xdotool type --delay 55 "${action#t:}"; xdotool key Return ;;
        m:*) read -r x y <<< "${action#m:}"; xdotool mousemove "$x" "$y" ;;
        p:*) read -r x y button <<< "${action#p:}"; button=${button:-1}
             xdotool mousemove "$x" "$y"; sleep .12
             xdotool mousedown "$button"; sleep .12; xdotool mouseup "$button" ;;
        s:*) import -window "$w" "${action#s:}" ;;
        *) echo "Unknown action: $action" >&2; exit 2 ;;
    esac
    sleep .18
done
