# stop.sh [all] : stop only our Basilisk II; "all" also our openbox and Xvfb
. $HOME/work/minicad-mac-1/scripts/lib.sh
list=$(ours); resume
for p in $list; do kill $p 2>/dev/null; done; sleep 2
for p in $list; do kill -9 $p 2>/dev/null; done
if [ "$1" = all ]; then kill $(cat $J/emu/openbox.pid) 2>/dev/null; kill $(cat $J/emu/xvfb.pid) 2>/dev/null; fi
rm -f $J/emu/b2.pid
