#!/bin/bash
# stop.sh - ends only what boot.sh started
cd ~/work/pv-elite; read X U < pids
[ -n "$U" ] && [ "$(cat /proc/$U/comm 2>/dev/null)" = dosbox-x ] && { kill -CONT $U; kill $U; sleep 1; kill -9 $U 2>/dev/null; }
[ "$1" = all ] && [ "$(cat /proc/$X/comm 2>/dev/null)" = Xvfb ] && kill $X
:
