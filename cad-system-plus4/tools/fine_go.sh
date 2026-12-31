# tools/box timeout 170 bash go.sh make|open NAME...   (Xvfb :440 only for the length of this run)
W=~/work/cad-system-plus4-data; cd $W || exit 1
[ -f disk/data.d64 ] || c1541 -format "cadc4 fine,01" d64 disk/data.d64 >/dev/null 2>&1
Xvfb :440 -screen 0 1024x768x24 -nolisten tcp >xvfb.log 2>&1 </dev/null & X=$!
sleep 1
LANG=C.UTF-8 "${WORKSHOP:?}"/tools/sandbox --display 440 "$W" -- bash $W/scripts/fine_inner.sh $W "$@" 2>&1 | grep -v --line-buffered "^$" | tee -a open.log | cut -c1-150
kill $X; wait $X 2>/dev/null
if [ "$1" = make ]; then shift; for n in "$@"; do c1541 disk/data.d64 -read "$n,s" out/$n.seq >/dev/null 2>&1; [ -s out/$n.seq ] || echo "NO FILE $n"; done; fi
