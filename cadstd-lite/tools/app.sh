#!/bin/bash
# app.sh PROGRAM ARGS - on EMU_HOST: runs a Windows program in a virtual desktop on the hidden display
. ~/tmp/cadstd-lite-learn/env.sh; hidden_ready 231 || exit 1
[ -f paused ] && bash pause.sh off
setsid nohup nice unshare -rn /usr/local/bin/wine explorer /desktop=cad,$SCR "$@" >app.log 2>&1 &
sleep 4
