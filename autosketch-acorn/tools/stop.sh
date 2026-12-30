# stop.sh [all] - end my RPCEmu (its own process group); "all" ends my display too
. "$(dirname "$0")/env.sh"; cd $W
mine() { tr '\0' ' ' </proc/$1/cmdline 2>/dev/null | grep -q -e oc-try-autosketch-acorn -e "Xvfb :$N"; }
p=$(pid); if [ -n "$p" ] && mine $p; then kill -CONT -- -$p 2>/dev/null; kill -- -$p 2>/dev/null; sleep 2; kill -0 $p 2>/dev/null && kill -9 -- -$p; fi; : >emu.pid
if [ "$1" = all ]; then q=$(cat xvfb.pid 2>/dev/null); [ -n "$q" ] && mine $q && kill $q; : >xvfb.pid; fi; true
