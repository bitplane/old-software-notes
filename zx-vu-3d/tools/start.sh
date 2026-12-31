#!/bin/bash
# Run with: tools/box timeout 60 bash $W/scripts/start.sh [TAPE]
W=${W:-~/work/zx-vu-3d}; D=${D:-156}
TAPE=${1:-$W/vu3d-a.tzx}
if ! DISPLAY=:$D xdotool getmouselocation >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 640x480x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid; sleep 1
fi
setsid ${OC:?set OC to the workshop folder}/tools/sandbox --display $D $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy \
  fuse-sdl --no-sound --no-auto-load --machine 48 --rom-48 $W/48.rom --tape "$TAPE" $FUSEOPTS >$W/fuse.log 2>&1 &
echo $! >$W/fuse.pid; sleep 4; cat $W/fuse.log
