# Helpers for scripts run in the box:  . .../notes/tools/lib.sh ; boot; load MIXED; d ...
# One boot and about 80 s of commands per script; run it with  tools/box timeout 170 bash script.sh
export TBX_DISPLAY=${TBX_DISPLAY:-177} SPEED=${SPEED:-2}
T=$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")
d(){ bash $T/d.sh "$@"; }
boot(){ bash $T/stop.sh >/dev/null 2>&1; TBX_BOOT=${BOOT:-28} bash $T/start.sh; d home w:2 c:320,260 w:6; }
# load NAME: Files > Load, NAME.TBX from C:\TBX. Do not send "home" after this: it pans the view (edge panning).
load(){ d m:90,8 w:2 c:80,63 w:12 t:$1.TBX w:5 k:Return w:14; }
# Edit command at menu height $1 (31 Copy, 47 Move, 79 Delete, 111 Rotate, 127 Mirror), then a WINDOW capture round MIXED's circle
cap(){ d m:200,8 w:3 c:200,$1 w:8 c:230,$(($1+10)) w:5 at:200,$1 c:340,105 w:5 c:420,180 w:8; }
