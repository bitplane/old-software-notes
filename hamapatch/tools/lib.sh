# . lib.sh : helpers on top of x  (window maximised)
. $(dirname ${BASH_SOURCE[0]})/env.sh
x(){ $W/scripts/x "$@"; }
field(){ x "k End" "k shift+Home" "t $1" "k Return" "w ${2:-2}"; }
saveas(){ x "c 14 37" "w 0.5" "c 38 108" "w 2"; field "C:\\t\\$1.hmp"; }
openf(){ x "c 14 37" "w 0.5" "c 32 74" "w 2"; field "C:\\t\\$1.hmp" 3; }
newdoc(){ x "c 14 37" "w 0.5" "c 30 57" "w 1.5"; }
quit(){ cont; alive && kill $(cat $W/sandbox.pid); sleep 2; }
start(){ quit; bash $W/scripts/up.sh; sleep 13; x "c 512 411" "w 7" "c 735 16" "w 1"; }
ins(){ x "c 132 41" "w 0.5" "m 150 58" "w 0.7" "c 333 $1" "w 1"; }  # 57 sphere 74 cyl 91 cone 108 c4 125 c8 142 box 159 plane 176 square 193 star
