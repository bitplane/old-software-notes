#!/bin/bash
W=~/work/zx-vu-3d; D=304
if ! DISPLAY=:$D xdotool getmouselocation >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 640x480x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 2
  DISPLAY=:$D setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid; sleep 2
fi
setsid timeout ${LIFE:-3000} ~/oldcad-data/tools/sandbox --display $D $W -- env SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy \
  fuse-sdl --no-sound --no-auto-load --no-statusbar --machine 48 --rom-48 $W/48.rom --tape ${TAPE:-$W/vu3d-a.tzx} >$W/fuse.log 2>&1 &
echo $! >$W/fuse.pid; sleep 5; cat $W/fuse.log
