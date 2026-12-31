# s14.sh NAME... - restart, open each $.D drawing, picture it (shots/open-NAME.png), close it
W=$HOME/work/risccad-8; cd $W; . tools/env.sh; export P=b
BOOT=18 timeout 100 bash tools/fresh.sh >/dev/null; first=1
for n in "$@"; do bash tools/d.sh k:F12 w:.5 "t:filer_run HostFS::HostFS.\$.D.$n" k:Return w:1 k:Return w:2
  [ $first = 1 ] && bash tools/d.sh g:27,27,27,420 w:1; first=0
  bash tools/d.sh s:open-$n c:28,30 w:1; done
