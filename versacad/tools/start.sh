#!/bin/bash
# start.sh CDIR DISPLAYNUM : hidden display + DOSBox-X with CDIR as C:, then runs the VersaCAD menu.
#   VCW=dir      folder for run/ and shots/ (default ~/work/versacad)
#   AUTOCMD='…'  DOS commands to run instead of 'vcad53' ('' = stay at the prompt)
#   FLOPPY=dir   also mount dir as A: (for reinstalling)
T=$(dirname "$(realpath "$0")"); W=${VCW:-$HOME/tmp/oc-try-versacad}
[ $# = 2 ] || { echo "usage: start.sh CDIR DISPLAYNUM"; exit 1; }
C=$(realpath "$1"); N=$2
[[ $N =~ ^[0-9]+$ ]] && [ $N -ge 100 ] || { echo "use your own hidden display number (>=100)"; exit 1; }
[ -d "$C/VCAD53" ] || [ -n "$FLOPPY" ] || { echo "no VCAD53 in $C"; exit 1; }
source ~/oldcad-data/shared/tools/hidden-display.sh
[ -e /tmp/.X11-unix/X$N ] && { echo "display :$N already exists"; exit 1; }
mkdir -p "$W/run" "$W/shots"
Xvfb :$N -screen 0 1600x1200x24 -nolisten tcp >"$W/run/xvfb-$N.log" 2>&1 &
echo $! > "$W/run/xvfb-$N.pid"
hidden_ready $N || exit 1
CONF=$W/run/dosbox-$N.conf
sed "s#@TOOLS@#$T#" "$T/dosbox.conf" > "$CONF"
{ echo "mount c \"$C\""
  [ -n "$FLOPPY" ] && echo "mount a \"$(realpath "$FLOPPY")\" -t floppy"
  echo "c:"; printf 'set path=z:\\;c:\\vcad53\\utils\n'; echo "${AUTOCMD-vcad53}"; } >> "$CONF"
cd "$W/run"
DISPLAY=:$N setsid dosbox-x -conf "$CONF" -nopromptfolder -defaultconf >"$W/run/dosbox-$N.log" 2>&1 &
echo $! > "$W/run/dosbox-$N.pid"
sleep 4
echo "display :$N dosbox pid $(cat "$W/run/dosbox-$N.pid") xvfb pid $(cat "$W/run/xvfb-$N.pid")"
echo "after VersaCAD's graphics screen is up, run once:  vk.py -d $N capture"
