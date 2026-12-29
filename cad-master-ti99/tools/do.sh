#!/bin/bash
# do.sh FILE : run the commands in FILE (see drive.lua) in the running MAME, then pause it.  Inside the box.
W=${W:-$HOME/work/cad-master-ti99}; R=$W/emu/run; p=$(cat $R/pid)
[ "$(cat /proc/$p/comm 2>/dev/null)" = mame ] || { echo "mame is not running"; tail $R/mame.log; exit 1; }
rm -f $R/done; cp "$1" $R/cmd.tmp; mv $R/cmd.tmp $R/cmd; kill -CONT $p
for i in $(seq 600); do [ -f $R/done ] && break; [ -d /proc/$p ] || break; sleep 0.3; done
[ -d /proc/$p ] && kill -STOP $p
cat $R/done 2>/dev/null || { echo "no answer"; tail $R/mame.log; }
