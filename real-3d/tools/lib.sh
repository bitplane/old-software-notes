# helpers, run inside the box
export DISPLAY=:${D:-159}; J=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); S=$J/shots; mkdir -p $S
d() { python3 $J/drive.py ${D:-159} "$@"; }
# m X1 Y1 [X2 Y2 ...] choose from the menus
m() { xdotool mousemove 120 57; sleep .3; xdotool mousedown 3; sleep .8; while [ $# -ge 2 ]; do xdotool mousemove $1 $2; sleep .5; shift 2; done; xdotool mouseup 3; sleep 2; }
# mh NAME points... : picture while highlighted, then release away from the menu
mh() { n=$1; shift; xdotool mousemove 120 57; sleep .3; xdotool mousedown 3; sleep .8; while [ $# -ge 2 ]; do xdotool mousemove $1 $2; sleep .6; shift 2; done; import -window root $S/$n.png; xdotool mousemove 500 650; sleep .3; xdotool mouseup 3; sleep 1; }
shot() { sleep .8; import -window root $S/$1.png; }
sheet() { out=$1; shift; python3 -c "
import sys
from PIL import Image,ImageDraw
S='$S';n=sys.argv[1:];cw,ch=640,480
cols=2 if len(n)<=4 else 3;rows=(len(n)+cols-1)//cols
c=Image.new('RGB',(cols*cw,rows*ch),'red')
for i,x in enumerate(n):
    im=Image.open(f'{S}/{x}.png').crop((32,24,992,744)).resize((cw,ch))
    ImageDraw.Draw(im).text((5,ch-12),x,fill='white')
    c.paste(im,((i%cols)*cw,(i//cols)*ch))
c.save(S+'/$out.png')
" "$@"; }
