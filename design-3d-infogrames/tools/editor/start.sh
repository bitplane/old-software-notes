#!/bin/bash
# start.sh : run from the workshop folder inside the box. D=512. Design 3D, part 18 pair.
D=512; W=~/work/design-3d-infogrames/d18; S=$PWD
. "$S/shared/tools/hidden-display.sh"
if DISPLAY=:$D xdpyinfo >/dev/null 2>&1; then echo "display :$D already up" >&2; exit 1; fi
setsid Xvfb ":$D" -screen 0 1024x768x24 -nolisten tcp >"$W/xvfb.log" 2>&1 & echo $! >"$W/xvfb.pid"
hidden_ready "$D" || exit 1
setsid "$S/tools/sandbox" --display "$D" "$(dirname "$W")" -- env LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 SDL_AUDIODRIVER=dummy \
  fs-uae "$W/amiga.fs-uae" --base_dir="$W/base" --kickstart_file="$S/shared/amiga/KICK31.ROM" \
  --hard_drive_0="$W/sys" --hard_drive_0_label=System \
  --hard_drive_1="$W/3d/3D" --hard_drive_1_label=3D \
  --hard_drive_2="$W/work" --hard_drive_2_label=Work \
  --hard_drive_3="$W/tools/TOOLS" --hard_drive_3_label=TOOLS >"$W/fs-uae.log" 2>&1 &
echo $! >"$W/fsuae.pid"
sleep 14
DISPLAY=:$D import -window root "$W/shots/start.png"
echo "up xvfb $(cat "$W/xvfb.pid") sandbox $(cat "$W/fsuae.pid")"
