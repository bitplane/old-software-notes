# open.sh [NAME] - restart, open $.D.NAME (or a new drawing if none) and arrange the windows. Left paused.
. "$(dirname "$0")/env.sh"; cd $W; export P=b
BOOT=20 timeout 100 bash tools/fresh.sh >/dev/null
if [ -n "$1" ]; then bash tools/d.sh w:1 k:F12 w:1 "t:filer_run HostFS::HostFS.\$.D.$1" k:Return w:2 k:Return w:4
else bash tools/d.sh w:2 c:901,757 w:4; fi
bash tools/d.sh g:28,198,975,120 w:1 c:600,450 w:1 g:7,60,7,720 w:1 c:600,450 w:1
