W=${W:-$HOME/work/animasia-3d}
if [ -f $W/cfg/mame.pid ]; then
  s=$(cat $W/cfg/mame.pid)
  tree(){ ps -e -o pid=,ppid= | awk -v r="$(cat $W/cfg/mame.pid 2>/dev/null)" '{p[$1]=$2} END{for(i in p){j=i; while(j>1){if(j==r){print i; break}; j=p[j]}}}'; }
  l=$(tree)
  if tr '\0' ' ' </proc/$s/cmdline 2>/dev/null | grep -q oc-try-animasia-3d; then
    for p in $l; do kill -CONT $p; done; echo exit > $W/cfg/cmd.txt; sleep 3; for p in $l; do kill $p 2>/dev/null; done; fi
  rm -f $W/cfg/mame.pid
fi
