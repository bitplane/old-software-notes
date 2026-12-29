# drive: cont, do actions, pause.  d21.sh "c X Y" "y CMD" "s NAME" ...
. "$(dirname "$0")/env.sh"; export DISPLAY=:$D
pids(){ for p in /proc/[0-9]*; do { tr "\0" "\n" <$p/environ | grep -qx "WINEPREFIX=$J/p$V"; } 2>/dev/null && echo ${p#/proc/}; done; }
own(){ for q in $(pids); do [ "$q" != $$ ] && [ "$q" != "$BASHPID" ] && grep -qiE 'wine|varicad|\.exe|C:' /proc/$q/cmdline 2>/dev/null && echo $q; done; }
P=$(own); [ -n "$P" ] && kill -CONT $P 2>/dev/null; sleep 0.7
for a in "$@"; do
  set -f; set -- $a; set +f
  case $1 in
    c) xdotool mousemove $2 $3; sleep 0.3; xdotool mousedown 1; sleep 0.2; xdotool mouseup 1; sleep 1;;
    r) xdotool mousemove $2 $3; sleep 0.3; xdotool mousedown 3; sleep 0.2; xdotool mouseup 3; sleep 1;;
    m) xdotool mousemove $2 $3; sleep 0.9;;
    k) shift; for kk in "$@"; do xdotool key $kk; sleep 0.4; done; sleep 0.5;;
    t) xdotool type --delay 110 -- "${a#t }"; sleep 0.6;;
    y) xdotool type --delay 110 -- "${a#y }"; sleep 0.4; xdotool key Return; sleep 1.2;;
    w) sleep $2;;
    s) import -window root $J/pf/$2.png;;
    cr) import -window root -crop $3 $J/pf/$2.png;;
  esac
done
P=$(own); [ -n "$P" ] && kill -STOP $P 2>/dev/null; echo paused: $(echo $P | wc -w)
