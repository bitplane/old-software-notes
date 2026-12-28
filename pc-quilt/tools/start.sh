#!/bin/sh
# start.sh - Xvfb on :$N and DOSBox-X with Windows 3.1 from $W/hd/C, running PC Quilt.
#   start.sh             start the program, in its own folder
#   start.sh pm          start Windows only (Program Manager)
#   start.sh 'C:\X.EXE'  start Windows with that program
# DOSDATE=MM/DD/YYYY sets the date inside DOSBox-X first (slashes; dashes are ignored).
HERE=$(cd "$(dirname "$0")" && pwd)
. "$HERE/env.sh"
. "$HOME/tmp/oldcad-data/shared/tools/hidden-display.sh"
mkdir -p "$W/shots" "$W/home"
if ! xdpyinfo -display ":$N" >/dev/null 2>&1; then
  setsid nohup Xvfb ":$N" -screen 0 1280x960x24 -nolisten tcp -extension GLX >"$W/xvfb.log" 2>&1 &
  echo $! >"$W/xvfb.pid"
fi
hidden_ready "$N" || exit 1
case ${1:-} in
  '') DIR='\PROGRAMF\PCQUILT\PCQUILTD'; RUN='PCQWDEMO.EXE';;
  pm) DIR='\'; RUN='';;
  *)  DIR='\'; RUN=$1;;
esac
cat >"$W/dosbox.conf" <<CONF
[sdl]
output=surface
autolock=true
waitonerror=false
showmenu=false
mouse_emulation=always
sensitivity=100
[log]
logfile=$W/dosbox.log
[dosbox]
machine=svga_s3
memsize=32
quit warning=false
captures=$W/capture
[cpu]
core=normal
cputype=486
cycles=fixed 60000
[mixer]
nosound=true
[midi]
mididevice=none
[dos]
files=127
[autoexec]
mount c "$W/hd/C"
c:
path c:\windows
set temp=c:\windows\temp
${DOSDATE:+date $DOSDATE}
cd $DIR
win $RUN
CONF
cd "$W" || exit 1
DISPLAY=":$N" HOME="$W/home" setsid nohup dosbox-x -conf "$W/dosbox.conf" -fastlaunch -nomenu >"$W/dosbox.out" 2>&1 &
echo $! >"$W/dosbox.pid"
sleep "${WAIT:-14}"
# one click in the window captures the mouse
DISPLAY=":$N" xdotool mousemove 640 480 click 1
rm -f "$W/mouse.pos"
echo "DOSBox-X pid $(cat "$W/dosbox.pid") on :$N"
