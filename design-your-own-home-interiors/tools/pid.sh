# finds my own MAME below the process number saved by up.sh
mpid() { local q="$(cat $W/cfg/auto.pid 2>/dev/null)" p n=""; while [ -n "$q" ]; do p=${q%% *}; q=${q#$p}; q=${q# }
  [ "$(cat /proc/$p/comm 2>/dev/null)" = mame ] && { echo $p; return; }
  n=$(cat /proc/$p/task/$p/children 2>/dev/null); q="$n $q"; q=${q# }; q=${q% }; done; }
