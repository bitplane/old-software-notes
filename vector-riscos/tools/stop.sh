#!/bin/bash
# stop.sh [all] - end my emulator by its process id; "all" ends my display too
cd $HOME/tmp/oc-learn-vector-riscos
p=$(cat emu.pid 2>/dev/null); if [ -n "$p" ] && tr '\0' ' ' </proc/$p/cmdline | grep -q oc-learn-vector-riscos; then kill -- -$p 2>/dev/null; sleep 2; kill -0 $p 2>/dev/null && kill -9 -- -$p; fi; : >emu.pid
if [ "$1" = all ]; then q=$(cat xvfb.pid 2>/dev/null); [ -n "$q" ] && tr '\0' ' ' </proc/$q/cmdline | grep -q 'Xvfb :188' && kill $q; : >xvfb.pid; fi; true
