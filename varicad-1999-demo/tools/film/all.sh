# the whole take, unattended: all.sh first|rest   (run in the box, SHOP = workshop root)
W=$(cd "$(dirname "$0")/.." && pwd); cd $W
t() { timeout 280 python3 -I -c "import sys; sys.path.insert(0,'tools'); import take; [take.say(n, getattr(take,n)) for n in sys.argv[1:]]" "$@"; }
if [ $1 = first ]; then
  bash tools/stop.sh; mkdir -p sh take voice; rm -f take/events.json
  SHOP=${SHOP:?} H=728 timeout 80 bash tools/start.sh
  t a1 a2 a3 a4 a5 a6 a7 b1 b2 b3 b4 b5
  bash tools/x.sh 'y plb' 'y zau' 'w 2' 's chk' 'y piz' 'y zau' 'w 2'
else
  t c1 c2 c3 c4 c5
  timeout 60 python3 -I -c "import sys; sys.path.insert(0,'tools'); import take; take.d0()"
  t d1 d2 d3 d4 d5 d6 d7 d8 d9 d10 e1
fi
