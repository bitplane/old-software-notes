#!/bin/bash
# tools/box bash ~/work/cad-gem-c64/scripts/start.sh
# Starts CAD GEM (work copy cadgem.d64 in drive 8) in VICE x64sc on display 153.
W=$HOME/work/cad-gem-c64; D=153; cd "$W" || exit 1
[ -S /tmp/.X11-unix/X$D ] || { setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1; }
printf '%s\n' '[Version]' ConfigVersion=3.9 '' '[C64SC]' KeySetEnable=1 KeySet1North=65455 KeySet1South=65450 \
  KeySet1West=65453 KeySet1East=65451 KeySet1Fire=65421 >vicerc
LANG=C.UTF-8 setsid ~/oldcad-data/tools/sandbox --display $D "$W" -- bash $W/scripts/inner.sh $W >vice.log 2>&1 </dev/null &
echo $! >vice.pid
