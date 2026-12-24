#!/bin/bash
# boot.sh - on EMU_HOST: starts the hidden display and makes the Wine prefix
. ~/tmp/cadstd-lite-learn/env.sh
xdpyinfo >/dev/null 2>&1 || { setsid nohup Xvfb :231 -screen 0 1280x960x24 >/dev/null 2>&1 & echo $! > xvfb.pid; }
hidden_ready 231 || exit 1
[ -d prefix ] || { mkdir prefix; W wineboot -i >boot.log 2>&1; }
rm -f prefix/dosdevices/z:
for l in prefix/drive_c/users/*/*; do [ -L "$l" ] && { rm "$l"; mkdir "$l"; }; done
ls -la prefix/dosdevices prefix/drive_c/users/*
