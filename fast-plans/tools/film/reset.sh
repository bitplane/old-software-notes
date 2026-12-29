#!/bin/bash
# fresh program: stop, put the settings and an empty drawing folder back, start again.  reset.sh N
W=$(dirname "$(dirname "$(readlink -f "$0")")"); P="$W/wineprefix/drive_c/Fast Plans61"
bash $W/t/stop.sh; sleep 4
mv "$P/dwgs" "$P/dwgs.$1"; mkdir "$P/dwgs"; mv "$P/cfg" "$P/cfg.$1"; cp -a "~/work/fast-plans/wineprefix/drive_c/Fast Plans61/cfg" "$P/cfg"
bash $W/t/start.sh 960x540 >/dev/null
export DISPLAY=:316
timeout 20 xdotool search --name '^Wine.Help' windowkill; sleep 2
timeout 20 xdotool search --name '^FAST.PLANS' windowsize 960 540 windowmove 0 0; sleep 3
