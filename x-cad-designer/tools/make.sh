#!/bin/bash
# make.sh MODE [NAME...] (in the box, from the workshop folder): write the startup file, boot, wait until no new
# file has appeared for 20 s (pressing OK on the HPGL box), leave a picture in shots/make.png, stop.
W=$(cd "$(dirname "$0")" && pwd); M=$1
python3 -B -I "$W/gen.py" "$@" > "$W/sys/s/XcadDesigner-startup"
bash "$W/run.sh" 527 >/dev/null
export DISPLAY=:527; last=""; same=0
for i in $(seq 1 600); do
  sleep 1
  if [ $M = hpgl ]; then
    c=$(import -window root -crop 1x1+320+275 txt:- | tail -1)
    case "$c" in *'#AA0000'*) xdotool mousemove 358 411; sleep 0.2; xdotool mousedown 1; sleep 0.15; xdotool mouseup 1; sleep 0.6; same=0;; esac
  fi
  now=$(ls "$W/sys/drawings" | wc -l); if [ "$now" = "$last" ]; then same=$((same+1)); else same=0; last=$now; fi
  [ $same -ge ${IDLE:-20} ] && break
done
import -window root "$W/shots/make.png"
bash "$W/stop-all.sh" >/dev/null
echo "files in drawings: $(ls "$W/sys/drawings" | grep -v uaem | wc -l), after $i s"
