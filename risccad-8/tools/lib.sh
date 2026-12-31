. "$(dirname "$0")/env.sh"; cd $W; export P=b
d(){ bash tools/d.sh "$@"; }
save(){ d c:33,730 w:2 u:HostFS::HostFS.\$.D.$1 k:Return w:3; }
sel(){ d c:23,55 w:1 c:23,325 w:1 m:700,300 k:Control_L+a w:1; }
wipe(){ sel; d k:Control_L+k w:2 c:630,502 w:2; }
