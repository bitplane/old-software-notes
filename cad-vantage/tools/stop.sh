#!/bin/bash
# stop.sh - ends CAD Vantage and this prefix's Wine; "all" ends the hidden display too
. ~/tmp/cad-vantage-learn/tools/env.sh; kill $(ps -o pid= --ppid $(cat app.pid)) 2>/dev/null; box /opt/wine-stable/bin/wineserver -k; sleep 1
[ "$1" = all ] && kill $(cat xvfb.pid); rm -f app.pid
