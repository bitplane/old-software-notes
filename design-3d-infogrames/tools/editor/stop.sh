#!/bin/bash
# stop.sh : stop only what start.sh started (pid files beside this script). Run inside the box.
W=$(cd "$(dirname "$0")" && pwd)
for p in fsuae xvfb; do [ -f "$W/$p.pid" ] && kill "$(cat "$W/$p.pid")" 2>/dev/null; sleep 2; done
