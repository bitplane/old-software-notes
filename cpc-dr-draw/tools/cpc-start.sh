#!/bin/bash
# tools/box bash ~/work/cpc-dr-draw/kit/cpc-start.sh JOB DISPLAY diskA.dsk [diskB.dsk] [extra cap32 options]
# diskA/diskB are paths inside the work folder, relative to it. "-" = no disk. Work on copies: changes are written back.
J=$1 D=$2 A=$3; shift 3; B=; case ${1-} in *.dsk|*.DSK) B=$1; shift;; esac
W=$HOME/tmp/oc-$J; K=$W/kit; cd "$W" || exit 1
if [ ! -S /tmp/.X11-unix/X$D ]; then
  setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & echo $! >xvfb.pid; sleep 1
  DISPLAY=:$D setsid openbox >openbox.log 2>&1 </dev/null & echo $! >openbox.pid; sleep 1
fi
sed "s|__SHARE_PATH__|$K|g" $K/cap32.cfg.tmpl > $K/cap32.cfg
d=(); [ "$A" != - ] && d+=("$W/$A"); [ -n "$B" ] && d+=("$W/$B")
setsid ${SHOP:-$HOME/tmp/oldcad-data}/tools/sandbox --display $D "$W" -- $K/cap32 -c $K/cap32.cfg \
  -O system.model=2 -O video.scr_fps=0 -O video.scr_led=0 -O sound.enabled=0 -O video.scr_scale=2 -O video.scr_style=0 \
  "$@" "${d[@]}" >cap32.log 2>&1 </dev/null &
echo $! >cap32.pid   # stop with: tap F10 (cpc-drive.sh cpc_quit), or kill $(cat cap32.pid) inside the box
sleep 4
