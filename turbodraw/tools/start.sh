#!/bin/bash
# Start TurboDraw in DOSBox-X (EGA) on hidden display :116, inside the box:
#   tools/box bash $SHOP/programs/turbodraw/new/notes/tools/start.sh
# EXTRA = lines added to the DOSBox-X config (e.g. $'[serial]\nserial1=file file:ser.out').
# Settings (environment): W = work folder (default ~/work/turbodraw), HD = DOS C: folder (default $W/run),
# N = display (default 116), CONF=print loads the EPSON and HPGL drivers too, CFG=name.cfg = command script for EZCAD.
here=$(dirname "$(readlink -f "$0")")
shop=${SHOP:-$(cd "$here/../../../../.." && pwd)}
W=${W:-$HOME/work/turbodraw}; N=${N:-116}; HD=${HD:-$W/run}
. $shop/shared/tools/hidden-display.sh
mkdir -p "$W/shots" "$HD"
[ -f "$HD/EZCAD.COM" ] || cp $shop/programs/turbodraw/original/turbodraw/x/* "$HD/"
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1024x768x24 -nolisten tcp >"$W/shots/xvfb.log" 2>&1 &
  echo $! > "$W/xvfb.pid"
fi
hidden_ready $N || exit 1
drv=""; [ "${CONF:-}" = print ] && drv=$'EPSON\nHPGL'
if [ -n "${CFG:-}" ]; then run="EGA"$'\n'"$drv"$'\n'"EZCAD $CFG"$'\n'"TBDRAW"; elif [ -n "$drv" ]; then run="EGA"$'\n'"$drv"$'\n'"EZCAD"$'\n'"TBDRAW"; else run=DRAW; fi
cat >"$W/run.conf" <<CONF
[sdl]
output=surface
autolock=false
[dosbox]
machine=ega
memsize=4
quit warning=false
[cpu]
cycles=fixed 20000
[render]
aspect=false
scaler=none
doublescan=false
${EXTRA:-}
[autoexec]
mount c $HD
c:
$run
CONF
setsid $shop/tools/sandbox --display $N "$(realpath "$W")" -- dosbox-x -conf "$(realpath "$W")/run.conf" -nomenu >"$W/shots/dosbox.log" 2>&1 &
echo $! > "$W/dosbox.pid"
sleep 6
