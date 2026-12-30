#!/bin/bash
# ends only what start.sh started, by pid; "stop.sh app" keeps the display
W=$(cd "$(dirname "$0")/.." && pwd)
k() { p=$(cat "$W/$1.pid" 2>/dev/null); [ -n "$p" ] && grep -qa "$2" /proc/$p/cmdline 2>/dev/null && kill $p; rm -f "$W/$1.pid"; }
k sandbox sandbox; sleep 3
[ "$1" = app ] && exit 0
k openbox openbox; k xvfb Xvfb; echo stopped
