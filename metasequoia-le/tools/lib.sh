# helpers for scripts run in the box: sv NAME saves as C:\d\NAME (SaveAs, maximised window); new = Ctrl+N
X=$HOME/work/metasequoia-le/tools/x.sh
x() { bash $X "$@"; }
sv() { x "c 14 36" "c 37 107" "w 1.5" "c 608 412" "w 0.5" "k Home" "k Return" "w 0.5" "c 510 382" "k End" "k shift+Home" "t $1" "k Return" "w 1.5"; }
op() { x "k ctrl+o" "w 1.5" "k End" "k shift+Home" "t $1" "w 0.3" "k Return" "w 1.5"; }
# pair SRC DST actions... : open SRC, Object Property, actions, OK, save as DST
pair() { local s=$1 d=$2; shift 2; op $s; x "c 916 100" "w 1" "$@" "s d_${d%.mqo}" "c 526 660" "w 1"; sv $d; }
# field X Y TEXT: click a text field, select all of it, type
field() { x "c $1 $2" "k End" "k shift+Home" "t $3"; }
# mpair SRC DST actions... : like pair, on the first material's Material Property
mpair() { local s=$1 d=$2; shift 2; op $s; x "c 955 480" "c 916 452" "w 1" "$@" "s d_${d%.mqo}" "c 607 687" "w 1"; sv $d; }
# ex N NAME : SaveAs with the Nth file type below mqo (1 suf 2 dxf 3 cob 4 x 5 sce 6 rds 7 pov), option dialog shot as opt_N
ex() { local d=""; for i in $(seq $1); do d="$d Down"; done; x "c 14 36" "c 37 107" "w 1.5" "c 608 412" "w 0.5" "k Home" "k $d" "k Return" "w 0.5" "c 510 382" "k End" "k shift+Home" "t $2" "c 673 384" "w 1.5" "s opt_$1" "k Return" "w 1.5" "s opt_$1b"; }
# sel SRC DST Y : open SRC, select all, Selected menu item at height Y, save as DST
sel() { op $1; x "k ctrl+a" "w 0.5" "c 147 36" "w 0.5" "c 180 $3" "w 1.5" "s d_${2%.mqo}"; sv $2; }
# obj SRC DST Y : open SRC, Object menu item at height Y, shot of dialog, Enter, save as DST
obj() { op $1; x "c 201 36" "w 0.5" "c 220 $3" "w 1.5" "s d_${2%.mqo}" "k Return" "w 2"; sv $2; }
