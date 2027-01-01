cd ~/work/bcad; $WORKSHOP/tools/pause -r oc-data-bcad >/dev/null 2>&1
p=$(cat my/dos.pid 2>/dev/null); [ "$p" ] && grep -q sandbox /proc/$p/cmdline && kill $p; sleep 2
: > my/dos.pid
