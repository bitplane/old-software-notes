# run.sh Ad3cad|Outline|stop : end our running program, start a fresh one
. "$(dirname "$0")/env.sh"
cd $W
if [ -f prog.pid ]; then p=$(cat prog.pid); case "$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null)" in *tools/sandbox*$W*) kill $p;; esac; rm prog.pid; sleep 2; fi
[ "$1" = stop ] && exit 0
setsid $WS/tools/sandbox --display 197 $W -- sh -c "cd $W/app && exec wine $1.exe" > $1.log 2>&1 &
echo $! > prog.pid
