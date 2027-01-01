# draw.sh NAME...  : make each drawing in a freshly started program and save it on disks/NAME.d64
. ~/work/cad-gem-c64/scripts/l.sh
# typed figure: name, points "x,y,z x,y,z ...", join keys (r = RETURN, p = +, m = -)
typed() { local p; newfig "$1"; for p in $2; do pt ${p//,/ }; done; tomain; if [ -n "${3:-}" ]; then local n=$(echo $2 | wc -w) a="$3"; join_ $(keys $n $a); tomain; else esc; fi; }
# join keys for lines "a-b c-d ..." (points from 0); join mode starts on point 0 and + wraps round
keys() { local n=$1 c=0 l a b i; shift; for l in "$@"; do a=${l%-*}; b=${l#*-}; for ((i=0;i<(a-c+n)%n;i++)); do echo p; done; echo r; for ((i=0;i<(b-a+n)%n;i++)); do echo p; done; echo r; c=$b; done; }
chain() { local i s=""; for ((i=0;i<$1;i++)); do s="$s $i-$((i+1))"; done; echo $s; }
ring() { local i s=""; for ((i=0;i<$1;i++)); do s="$s $i-$(((i+1)%$1))"; done; echo $s; }
loadfig() { mmenu $MDISK; sure $DLOAD; attach $W/disks/$1.d64; fire; sleep 1; warp on; settle 6; warp off; goto 40 62; local a=$(h); fire; warp on; changed "$a" 50 load; settle 8; warp off; attach $W/cadgem.d64; }
SQ="-50,-30,0 50,-30,0 50,30,0 -50,30,0"
BOXP="-40,-30,-20 40,-30,-20 40,30,-20 -40,30,-20 -40,-30,20 40,-30,20 40,30,20 -40,30,20"
# bottom ring, top ring, four uprights; join mode starts on point 1
BOXL="0-1 1-2 2-3 3-0 4-5 5-6 6-7 7-4 0-4 1-5 2-6 3-7"
LINE="-60,-20,0 60,20,0"
# VIEW of a loaded box, then one operation: $1 top x, $2 word x (or -), $3 word y, then typed values
vbox() { loadfig box; view; vmenu; item $1 50; [ $2 != - ] && item $2 $3; shift 3; local x; for x in "$@"; do v $x; done; warp on; settle 10; warp off; settle; shot after_$N; vmenu; leave; }
esel() { loadfig square; mmenu $MEDIT; }
ask() { [ -n "${1:-}" ] && echo $1; }
for N in "$@"; do
  T=$(date +%s); fresh; A=
  case $N in
  line) typed $N "$LINE" "0-1";;
  line-x) typed $N "-60,-20,0 61,20,0" "0-1";;
  line-y) typed $N "-60,-20,0 60,21,0" "0-1";;
  line-z) typed $N "-60,-20,0 60,20,30" "0-1";;
  line-rev) typed $N "$LINE" "1-0";;
  line-twice) typed $N "$LINE" "0-1 0-1";;
  line-dot) typed $N "0,0,0" "0-0";;
  line-extra) typed $N "$LINE 0,50,0" "0-1";;
  points-only) typed $N "$LINE" "";;
  axes) typed $N "0,0,0 60,0,0 0,60,0 0,0,60" "0-1 0-2 0-3";;
  open) typed $N "-90,30,0 -45,-30,0 0,30,0 45,-30,0 90,30,0" "$(chain 4)";;
  closed) typed $N "-90,30,0 -45,-30,0 0,30,0 45,-30,0 90,30,0" "$(ring 5)";;
  triangle) typed $N "-50,40,0 50,40,0 0,-40,0" "$(ring 3)";;
  hexagon) typed $N "60,0,0 30,52,0 -30,52,0 -60,0,0 -30,-52,0 30,-52,0" "$(ring 6)";;
  square) typed $N "$SQ" "$(ring 4)";;
  hole) typed $N "-60,-60,0 60,-60,0 60,60,0 -60,60,0 -30,-30,0 30,-30,0 30,30,0 -30,30,0" "$(ring 4) 4-5 5-6 6-7 7-4";;
  box) typed $N "$BOXP" "$BOXL";;
  pyramid) typed $N "-50,40,-50 50,40,-50 50,40,50 -50,40,50 0,-60,0" "$(ring 4) 0-4 1-4 2-4 3-4";;
  limits) typed $N "-99,-99,-99 159,-99,-99 159,99,0 -99,99,0" "$(ring 4)";;
  z-big) typed $N "-50,0,-99 50,0,160" "0-1";;
  zigzag) P40=; for ((i=0;i<40;i++)); do P40="$P40 $((i*4-78)),$((i%2*60-30)),$((i%5*10))"; done; typed $N "$P40" "$(chain 39)";;
  name-long) typed "PART\x202" "$LINE" "0-1"; SAVEAS="part\x202\x20of\x2010";;
  name-diff) typed "first" "$LINE" "0-1"; SAVEAS="second";;
  two-one) typed aa "$LINE" "0-1"; typed bb "-50,40,0 50,40,0 0,-40,0" "0-1 1-2 2-0"; A=y;;
  two-sep) typed aa "$LINE" "0-1"; typed bb "-50,40,0 50,40,0 0,-40,0" "0-1 1-2 2-0"; A=n;;
  three-sep) typed aa "$LINE" "0-1"; typed bb "-50,40,0 50,40,0 0,-40,0" "0-1 1-2 2-0"; typed cc "0,0,0" "0-0"; A=n;;
  *) ;;
  esac
  [ "$(type -t more_$N)" = function ] && more_$N
  if [ -f $W/scripts/more.sh ]; then . $W/scripts/more.sh; fi
  save $N "${SAVEAS:-$N}" $A; SAVEAS=
  if python3 -B -I $W/scripts/d64.py $W/disks/$N.d64 $W/out/$N.seq >$W/out/$N.txt 2>&1; then echo "$N ok $(( $(date +%s)-T ))s: $(tail -1 $W/out/$N.txt | head -c 250)"; else echo "$N FAILED: $(head -c 200 $W/out/$N.txt)"; fi
done
