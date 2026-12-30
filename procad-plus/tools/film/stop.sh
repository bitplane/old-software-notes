#!/bin/bash
# stop.sh [all] - end my own emulator by its process group; "all" ends my hidden display too
W=${W:-$(cd "$(dirname "$0")/.." && pwd)}; cd "$W" || exit 1
p=$(cat emu.pid 2>/dev/null); if [ -n "$p" ] && tr '\0' ' ' </proc/$p/cmdline 2>/dev/null | grep -q -- "$W"; then kill -- -$p 2>/dev/null; sleep 2; kill -0 $p 2>/dev/null && kill -9 -- -$p; fi; : >emu.pid
if [ "$1" = all ]; then q=$(cat xvfb.pid 2>/dev/null); [ -n "$q" ] && tr '\0' ' ' </proc/$q/cmdline 2>/dev/null | grep -q Xvfb && kill $q; : >xvfb.pid; fi; true
