#!/bin/bash
# start.sh DISPLAY [fs-uae options]  : hidden display and FS-UAE with Kickstart 3.1, inside the box.
# Copy start.sh stop.sh drive.py amiga.fs-uae to ~/work/JOB/amiga/, then, from the workshop folder:
#   tools/box timeout 60 bash ~/work/JOB/amiga/start.sh DISPLAY
# amiga/sys is the boot drive SYS: and amiga/results is the shared drive Results:
D=${1:?display number}; shift
W=$(cd "$(dirname "$0")" && pwd); S=$PWD
[ -x "$S/tools/sandbox" ] || { echo "run this from the workshop folder" >&2; exit 2; }
. "$S/shared/tools/hidden-display.sh"
mkdir -p "$W/sys" "$W/results" "$W/base" "$W/shots" "$W/fb"
if DISPLAY=:$D xdpyinfo >/dev/null 2>&1; then echo "display :$D is already up: stop.sh first, or use your own number" >&2; exit 1; fi
setsid Xvfb ":$D" -screen 0 1024x768x24 -nolisten tcp -fbdir "$W/fb" >"$W/xvfb.log" 2>&1 & echo $! >"$W/xvfb.pid"
hidden_ready "$D" || exit 1
setsid "$S/tools/sandbox" --display "$D" "$(dirname "$W")" -- env LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 SDL_AUDIODRIVER=dummy \
  fs-uae "$W/amiga.fs-uae" --base_dir="$W/base" --kickstart_file="$S/shared/amiga/KICK31.ROM" \
  --hard_drive_0="$W/sys" --hard_drive_0_label=System \
  --hard_drive_1="$W/results" --hard_drive_1_label=Drawings --hard_drive_1_priority=-128 "$@" >"$W/fs-uae.log" 2>&1 &
echo $! >"$W/fsuae.pid"
sleep 12
DISPLAY=:$D import -window root "$W/shots/start.png"
echo "up: Xvfb $(cat "$W/xvfb.pid"), FS-UAE sandbox $(cat "$W/fsuae.pid"); picture in $W/shots/start.png"
