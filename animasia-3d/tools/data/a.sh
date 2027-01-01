# usage (in box): a.sh up S | q S STEPFILE [TIMEOUT] | dn S    ; S = session name, its folder is $W/s/S
W=~/work/animasia-3d; [ -d $W ] || W=~/work/animasia-3d; SB=$HOME/tmp/oldcad-data/tools/sandbox
op=$1; D=$W/s/$2
isrun(){ [ -f $D/cfg/mame.pid ] && [ "$(cat /proc/$(cat $D/cfg/mame.pid)/comm 2>/dev/null)" = mame ]; }
case $op in
up)
  mkdir -p $D/cfg/nvram $D/shots $D/run $D/cfg/diff $D/cfg/sta
  rm -f $D/cfg/q.txt $D/cfg/done.txt $D/cfg/ack.txt $D/cfg/mame.pid
  [ -f $D/run/data5.po ] || cp $W/run/data5.orig $D/run/data5.po
  [ -f $D/run/sys.po ] || cp $W/run/sys.orig $D/run/sys.po
  [ -f $D/run/anim.2mg ] || cp $W/run/anim.orig $D/run/anim.2mg
  st=(); [ -n "$STATE" ] && { mkdir -p $D/cfg/sta/apple2gs; cp $W/boot.sta $D/cfg/sta/apple2gs/boot.sta; st=(-state boot); }
  setsid $SB $W -- env W=$D SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy mame apple2gs -rompath "$W/roms2;$W/roms" -cfg_directory $D/cfg -nvram_directory $D/cfg/nvram -snapshot_directory $D/shots -diff_directory $D/cfg/diff -state_directory $D/cfg/sta -homepath $D/cfg -inipath $D/cfg -ramsize 4M -video none -noautoframeskip -frameskip 0 -seconds_to_run 100000 -sound none -skip_gameinfo -autoboot_script $W/scripts/eng.lua -autoboot_delay 0 -nothrottle -flop1 $D/run/data5.po -flop3 $D/run/sys.po -flop4 $D/run/anim.2mg "${st[@]}" >$D/cfg/mame.log 2>&1 </dev/null &
  p=$!; m=
  kids(){ local c; for c in $(ps -o pid= --ppid $1); do echo $c; kids $c; done; }
  for i in $(seq 20); do sleep 0.5; for z in $(kids $p); do [ "$(cat /proc/$z/comm 2>/dev/null)" = mame ] && m=$z; done; [ -n "$m" ] && break; done
  echo $m > $D/cfg/mame.pid; echo "$2 mame $m";;
q)
  isrun || { echo "not running"; tail -5 $D/cfg/mame.log; exit 1; }
  m=$(cat $D/cfg/mame.pid)
  rm -f $D/cfg/done.txt $D/cfg/ack.txt; cp $3 $D/cfg/q.tmp; mv $D/cfg/q.tmp $D/cfg/q.txt; kill -CONT $m; t0=$(date +%s)
  while [ ! -f $D/cfg/done.txt ] && [ $(( $(date +%s)-t0 )) -lt ${4:-100} ] && [ -d /proc/$m ]; do sleep 0.3; done
  kill -STOP $m 2>/dev/null
  cat $D/cfg/done.txt $D/cfg/ack.txt 2>/dev/null; echo "$2 took $(( $(date +%s)-t0 ))s";;
dn)
  if isrun; then m=$(cat $D/cfg/mame.pid); echo exit > $D/cfg/q.txt; kill -CONT $m
   for i in $(seq 40); do isrun || break; sleep 0.5; done; isrun && kill $m && echo killed; fi
  rm -f $D/cfg/mame.pid;;
esac
