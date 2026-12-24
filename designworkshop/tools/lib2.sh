# lib2.sh - the final drawings go in c:\dw
. ./lib.sh
WD=${WD:-dw}
SV(){ echo "k:shift+ctrl+s w:1.2 $(FN $1) w:.5"; }
FN(){ echo "k:Home k:shift+End t:c:\\$WD\\$1 k:Return w:2.5"; }
LN(){ echo "$(T line) m:$(pt $1) w:.4 dn:$(pt $1) w:.2 m:$(pt $(add $1 1,0,0)) w:.2 m:$(pt $2) w:.4 rl w:.4 $(T arrow)"; }
ALL(){ echo "$OFF $(SV $1.dw) shot:$1 $(X3 $1-3d.dxf) $(XP $1.pict) $(XQ $1.3dmf)"; }
SEL(){ echo "$(T arrow) $OFF $(ck pt $1)"; }
get(){ mkdir -p dw; rsync -q -a -e "ssh -o ClearAllForwardings=yes -o ControlPath=$PWD/work/ssh.sock" EMU_HOST:tmp/designworkshop-learn/box/pfx/drive_c/dw/ dw/; }
rd(){ python3 -I tools/dwread.py dw/$1.dw -v | cut -c1-${2:-330} | sed 2d; }
R(){ T=${T:-500} ./v "$@"; }
