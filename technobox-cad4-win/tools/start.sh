#!/bin/sh
# start.sh: hidden X display, openbox and DOSBox-X with Windows 3.1. Process ids are appended to $W/pids.
# DOSBox-X runs in the sandbox (tools/sandbox): only $W can be written. Xvfb and openbox stay outside.
# Settings: W = work folder holding C/ (Windows 3.1 with CAD4 installed in C:\CAD4BHV) and floppy/
# (both CAD4 floppies' files in one folder); D = display number (not 0 or 1); ROOT = workshop.
W=${W:-$HOME/tmp/oc-try-technobox-cad4-win}; D=${D:-2734}; ROOT=${ROOT:-$HOME/tmp/oldcad-data}
T=$(dirname "$(readlink -f "$0")")
. $ROOT/shared/tools/hidden-display.sh
mkdir -p $W/scripts $W/shots $W/home/.config $W/home/.local/share $W/home/.cache
# nothing may be written to the real home folder: DOSBox-X, openbox and Xvfb get their own
W=$(readlink -f "$W")
export HOME=$W/home XDG_CONFIG_HOME=$W/home/.config XDG_DATA_HOME=$W/home/.local/share XDG_CACHE_HOME=$W/home/.cache
sed "s,@W@,$W,g" $T/dosbox.conf > $W/scripts/dosbox.conf
if ! xdpyinfo -display :$D >/dev/null 2>&1; then
  setsid Xvfb :$D -screen 0 1024x768x24 -nolisten tcp >$W/xvfb.log 2>&1 & echo "xvfb $!" >>$W/pids
  hidden_ready $D || exit 1
  DISPLAY=:$D setsid openbox >$W/openbox.log 2>&1 & echo "openbox $!" >>$W/pids
  sleep 1
fi
# the pid is that of the sandbox: stopping it ends DOSBox-X too
setsid $ROOT/tools/sandbox --display $D $W -- dosbox-x -conf $W/scripts/dosbox.conf >$W/dosbox.out 2>&1 & echo "dosbox $!" >>$W/pids
