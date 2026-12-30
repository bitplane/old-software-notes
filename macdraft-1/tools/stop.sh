# stop.sh [all] : stop only our Basilisk II; "all" also our openbox and Xvfb
. $HOME/work/mac-two/scripts/lib.sh
list=$(ours); resume
for p in $list; do kill $p 2>/dev/null; done; sleep 2
for p in $list; do kill -9 $p 2>/dev/null; done
kill $(cat $J/emu/openbox.pid) 2>/dev/null
[ "$1" = all ] && kill $(cat $J/emu/xvfb.pid) 2>/dev/null
rm -f $J/emu/b2.pid
