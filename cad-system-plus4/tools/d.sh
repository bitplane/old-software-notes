#!/bin/bash
# tools/box timeout 300 bash d.sh ACTION...   runs actions, pauses xplus4 at the end
#   k:TEXT  keyboard buffer (VICE escapes: \x0d RETURN, \x11 down, \x91 up)     m:CMD  monitor command
#   s:SEC   wait     p:NAME  screenshot to shots/NAME.png
W=$HOME/work/cad-system-plus4; cd $W || exit 1
E=$(cat emu.pid); [ "$(cat /proc/$E/comm 2>/dev/null)" = xplus4 ] || { echo "no emulator"; exit 1; }
trap 'kill -STOP $E 2>/dev/null' EXIT
kill -CONT $E
mon() { timeout 10 bash -c 'printf "%s\n" "$1" > kb.fifo' _ "$1"; sleep .7; }
for a in "$@"; do
  v=${a#*:}
  case $a in
    k:*) mon "keybuf $v"; sleep 1;;
    m:*) mon "$v";;
    s:*) sleep $v;;
    p:*) mon "screenshot \"$W/shots/$v.png\" 2"; sleep .5;;
  esac
done
