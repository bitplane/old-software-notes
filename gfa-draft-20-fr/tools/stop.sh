# tools/box timeout 30 bash stop.sh [all]   stops the Hatari this folder started; "all" also its Xvfb
W=${GFA_WORK:-$HOME/work/gfa-draft-20-fr}
for f in hatari ${1:+xvfb}; do
  p=$(cat $W/st/$f.pid 2>/dev/null) || continue
  kill $p 2>/dev/null; sleep 1; kill -0 $p 2>/dev/null && kill -9 $p; rm $W/st/$f.pid
done
