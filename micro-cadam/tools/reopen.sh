# reopen.sh NAME SHOT: restart the machine, log on and CALL a filed drawing (run in tools/box)
W=${MCW:-$HOME/work/micro-cadam}; T=$(dirname "$(readlink -f "$0")"); Q="python3 -I $T/q.py"
$Q quit 2>/dev/null; sleep 1
MTOOLS_SKIP_CHECK=1 mdel -i $W/hd/d.img@@32256 ::/MCADAM/JRNL.TMP 2>/dev/null
$Q start s:22 t:MCADAM s:30 y:CAD,DEMO s:1 k:ret s:8 s:4 y:$1 s:2 k:ret s:15 shot:$2
