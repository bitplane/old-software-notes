#!/bin/bash
# restart TurboDraw for this film at its DOS menu (inside the box)
W=$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)
[ -f "$W/dosbox.pid" ] && kill "$(cat "$W/dosbox.pid")" 2>/dev/null
sleep 2
rm -f "$W/run/SLED.DRW" "$W/run/SLED.BAK"
W=$W N=297 SHOP=~/oldcad-data timeout 120 bash "$W/tools/start.sh"
