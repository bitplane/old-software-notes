# hidden display :$N (default 137) and openbox, once
SHOP=${SHOP:-~/oldcad-data}; N=${N:-137}; W=${W:-$HOME/work/qcad-1}
. $SHOP/shared/tools/hidden-display.sh
mkdir -p $W/run
if ! xdpyinfo -display :$N >/dev/null 2>&1; then
  setsid Xvfb :$N -screen 0 1024x768x24 -nolisten tcp >$W/run/xvfb.log 2>&1 &
  echo $! >$W/run/xvfb.pid
  hidden_ready $N || exit 1
  DISPLAY=:$N setsid openbox >$W/run/openbox.log 2>&1 &
  echo $! >$W/run/openbox.pid
fi
