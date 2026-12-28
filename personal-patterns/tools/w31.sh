#!/bin/sh
# w31.sh start jkt|chl : Windows 3.1 in DOSBox-X with the jackets or children's demo, on :2530
# w31.sh stop          : stop that DOSBox-X (by the process id noted at start)
W=$HOME/tmp/oc-try-personal-patterns
case $1 in
start)
  . "$HOME/tmp/oldcad-data/shared/tools/hidden-display.sh"
  export DISPLAY=:2530
  hidden_ready 2530 || exit 1
  [ -f "$W/win31/$2.conf" ] || { echo "usage: w31.sh start jkt|chl" >&2; exit 1; }
  cd "$W/win31" || exit 1
  nohup unshare --user --map-current-user --net dosbox-x -conf "$W/win31/$2.conf" > dosbox.out 2>&1 &
  echo $! > "$W/win31/dosbox.pid"
  sleep 3
  xdotool windowmove "$(xdotool search --onlyvisible --name DOSBox-X | head -1)" 0 0
  ;;
stop) kill "$(cat "$W/win31/dosbox.pid")" ;;
*) echo "usage: w31.sh start jkt|chl | stop" >&2; exit 1 ;;
esac
