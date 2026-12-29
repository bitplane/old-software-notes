#!/bin/bash
# start.sh NUM - Xvfb :NUM and DOSBox-X with C: = $W/hd, sitting in C:\KEYCAD (then type: keycad).
# Installs from the original disk image into $W/hd on first use. PIDs go to $W/pids.
W=${W:-$HOME/tmp/oc-try-keycad}; N=${1:?display}
WS=${WS:?set WS to the workshop folder}; HERE=$(cd "$(dirname "$0")" && pwd)
source $WS/shared/tools/hidden-display.sh
mkdir -p "$W"
if [ ! -f "$W/hd/KEYCAD/KEYCAD.EXE" ]; then
  mkdir -p "$W/unpack/floppy" "$W/hd/KEYCAD"
  7z x -o"$W/unpack/floppy" "$WS/programs/keycad/original/KeyCAD35.img" >/dev/null || exit 1
  unzip -q "$W/unpack/floppy/KEYCAD.ZIP" -d "$W/hd/KEYCAD" || exit 1
fi
if ! xdpyinfo -display ":$N" >/dev/null 2>&1; then
  Xvfb ":$N" -screen 0 1024x768x24 -nolisten tcp >/dev/null 2>&1 & echo "Xvfb $!" >> "$W/pids"
fi
hidden_ready "$N" || exit 1
sed "s#@HD@#$W/hd#" "$HERE/dosbox.conf" > "$W/dosbox.run.conf"
cd "$W" || exit 1
DISPLAY=":$N" nohup dosbox-x -conf "$W/dosbox.run.conf" -fastlaunch -nomenu >"$W/dosbox.log" 2>&1 &
echo "dosbox $!" >> "$W/pids"
