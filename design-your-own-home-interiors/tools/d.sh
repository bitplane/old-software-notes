# usage: d.sh STEP...  : resume MAME, run drive.py steps, pause MAME again
W=${W:-$HOME/work/dyoh-int}
mpid() { local q="$(cat $W/cfg/mame.pid)" p n=""; while [ -n "$q" ]; do p=${q%% *}; q=${q#$p}; q=${q# }
  [ "$(cat /proc/$p/comm 2>/dev/null)" = mame ] && { echo $p; return; }
  n=$(cat /proc/$p/task/$p/children 2>/dev/null); q="$n $q"; q=${q# }; q=${q% }; done; }
P=$(mpid); [ -n "$P" ] || { echo "MAME not running"; exit 1; }
kill -CONT $P
trap 'python3 -I $W/scripts/drive.py slow; kill -STOP $P' EXIT
trap 'exit 1' TERM INT
python3 -I $W/scripts/drive.py "$@"
