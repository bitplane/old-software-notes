#!/bin/bash
# tools/box timeout N bash .../lib/box.sh SCRIPT.py ARGS  (display 450; VICE runs in the sandbox and ends with the script)
W=~/work/giga-cad-plus; D=450; cd "$W" || exit 1
if ! [ -S /tmp/.X11-unix/X$D ]; then setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >log/xvfb.log 2>&1 </dev/null & echo $! >log/xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >log/openbox.log 2>&1 </dev/null & echo $! >log/openbox.pid; sleep 1; fi
xmodmap -display :$D -e 'keycode 21 = equal equal' -e 'keycode 191 = plus plus' -e 'keycode 192 = at at' -e 'keycode 193 = asterisk asterisk' -e 'keycode 194 = colon colon' -e 'keycode 195 = asciicircum asciicircum' 2>/dev/null
LANG=C.UTF-8 exec "${SHOP:?set SHOP to the workshop folder}"/tools/sandbox --display $D "$W" -- python3 -B -I "$@"
