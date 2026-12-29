# reopen.sh NAME... : from the disk-menu snapshot (empty object), load each object, screenshot shots/re-NAME.png
cd $HOME/work/giga-cad
for n in "$@"; do
  python3 scripts/d.py restore:disk,${DISK:-} kb:a wp:2 kb:$n\\x0d wp:6 still s:re-$n >/dev/null
done
