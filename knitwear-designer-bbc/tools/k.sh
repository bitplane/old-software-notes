#!/bin/bash
# k.sh ITEM... : "t:TEXT" types text, "k:NAME" presses a key (held 120 ms), "s:SECS" sleeps, "p:NAME" screenshot
. "$(dirname "$0")/env.sh"
for a in "$@"; do v=${a#?:}; case $a in
 t:*) xdotool type --delay 140 -- "$v";;
 k:*) xdotool keydown -- "$v"; sleep 0.12; xdotool keyup -- "$v"; sleep 0.2;;
 s:*) sleep $v;;
 p:*) bash "$(dirname "$0")/shot.sh" $v;;
esac; done
