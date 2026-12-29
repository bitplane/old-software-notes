# in tools/box: (re)start VICE with disks/work.d64 and wait for the start menu
W=~/work/giga-cad-plus; cd $W
[ -s vice.pid ] && kill -0 "$(cat vice.pid)" 2>/dev/null && { kill "$(cat vice.pid)"; sleep 2; }
[ -f disks/work.d64 ] || { cp disks/system.d64 disks/work.d64; for f in test "space shuttle" haus concorde; do c1541 disks/work.d64 -delete "ob.$f" >/dev/null 2>&1; done; c1541 disks/work.d64 -validate >/dev/null 2>&1; }
rm -f speed
bash scripts/start.sh 132; sleep 8
python3 -I scripts/g.py warp w:25 f w:15 f w:8 warp w:1 s:menu
