. "$(dirname "$0")/env.sh"
cd $W
bash $W/tools/run.sh stop
for n in openbox xvfb; do p=$(cat $n.pid); case "$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null)" in openbox*|Xvfb\ :197*) kill $p;; esac; done
sleep 3
ps -eo pid,args | grep -E 'Xvfb :197|oc-learn-active-dimensions-3' | grep -v -E 'grep|stop.sh' || echo "nothing of ours running"
