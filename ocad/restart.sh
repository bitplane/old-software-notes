#!/bin/bash
# restart.sh - end our own sandbox (number in sb.pid) and start OCAD again
. ~/work/ocad/s/lib.sh
if [ -f sb.pid ] && tr '\0' ' ' 2>/dev/null </proc/$(cat sb.pid)/cmdline | grep -q sandbox; then wake; kill $(tree $(cat sb.pid)) 2>/dev/null; sleep 2; fi
bash s/start.sh
m 513,441 w:1; shot start
