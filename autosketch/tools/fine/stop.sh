W=~/work/autosketch-data
tree(){ local p; echo $1; for p in $(pgrep -P $1); do tree $p; done; }
for f in app openbox xvfb; do [ -f $W/$f.pid ] && { p=$(cat $W/$f.pid); if [ -d /proc/$p ] && grep -qaE 'oc-autosketch-data|openbox|:411' /proc/$p/cmdline; then L=$(tree $p); kill -CONT $L 2>/dev/null; kill $L 2>/dev/null; sleep 1; fi; rm $W/$f.pid; }; done
