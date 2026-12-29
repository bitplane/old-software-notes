# stop only the program sandbox this folder started (by the recorded id)
W=$HOME/tmp/oc-learn-madori
p=$(cat $W/wine.pid 2>/dev/null); [ -n "$p" ] && ps -o args= -p $p | grep -q oc-learn-madori && kill $p; sleep 2
