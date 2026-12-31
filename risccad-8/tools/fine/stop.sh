# stop.sh [all] - end my RPCEmu (its own process group); "all" ends my display too
. "$(dirname "$0")/env.sh"; cd $W
p=$(cat emu.pid 2>/dev/null); if [ -n "$p" ] && tr "\0" " " </proc/$p/cmdline | grep -q oc-data-risccad-8; then python3 $SHOP/tools/pause -r $(basename $W) >/dev/null; kill -- -$p; sleep 1.5; kill -0 $p 2>/dev/null && kill -9 -- -$p; fi; : >emu.pid
if [ "$1" = all ]; then q=$(cat xvfb.pid 2>/dev/null); [ -n "$q" ] && tr "\0" " " </proc/$q/cmdline | grep -q "Xvfb :$N" && kill $q; : >xvfb.pid; fi; true
