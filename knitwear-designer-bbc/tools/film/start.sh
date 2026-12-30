#!/bin/bash
# start.sh ROMNAME MODEL DISC.ssd [more b-em options]; runs b-em in the sandbox on display $N
. "$(dirname "$0")/env.sh"
rom=$1 model=$2 disc=$3; shift 3
if ! xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo $! >$W/xvfb.pid; sleep 1
  setsid openbox >$W/openbox.log 2>&1 & echo $! >$W/openbox.pid; sleep 1
fi
python3 -I $W/scripts/mkcfg.py $W/emu/b-em/b-em.cfg $W/emu/run.cfg $rom
cd $W/emu/b-em
setsid $SHOP/tools/sandbox --display $N $W -- sh -c "cd $W/emu/b-em && exec ./b-em -cfg $W/emu/run.cfg -m$model -disc $W/$disc $*" >$W/bem.log 2>&1 &
echo $! >$W/bem.pid
sleep 4; w=$(xdotool search --name "^B-em" | head -1); [ -n "$w" ] && xdotool windowmove $w 0 0 windowactivate $w; sleep 1
