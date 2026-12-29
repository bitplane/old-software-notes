. $J/lib.sh
# s NAME STEP... : run drive steps, wait, photograph
s() { n=$1; shift; [ $# -gt 0 ] && d "$@"; sleep ${W:-3}; import -window root $S/$n.png; }
bars() { out=$1; shift; python3 - "$S" "$out" "$@" <<'P'
import sys
from PIL import Image,ImageDraw
S,out,*n=sys.argv[1:]
c=Image.new('RGB',(1010,len(n)*30),'black')
for i,x in enumerate(n):
    c.paste(Image.open(f'{S}/{x}.png').crop((50,42,974,70)),(80,i*30)); ImageDraw.Draw(c).text((5,i*30+8),x,fill='white')
c.save(f'{S}/{out}.png')
P
}
# p NAME STEP : run a step, photograph early (NAMEa, the whole message) and late (NAME)
p() { n=$1; shift; d "$@"; sleep .5; import -window root $S/${n}a.png; sleep 2; import -window root $S/$n.png; }
# del NAME : delete the level we are in (d, then a left click in a view)
del() { p ${1}d d; p ${1}e 160,200,1; }
# rep OUT BARNAMES... -- PICNAMES... : title bars above a contact sheet, one picture
rep() { local nm=$1; shift; b=(); while [ "$1" != -- ]; do b+=($1); shift; done; shift; bars ${nm}_b "${b[@]}"; sheet ${nm}_s "$@"
python3 - "$S" "$nm" <<'P'
import sys
from PIL import Image
S,o=sys.argv[1:]; a=Image.open(f'{S}/{o}_b.png'); b=Image.open(f'{S}/{o}_s.png')
c=Image.new('RGB',(max(a.width,b.width),a.height+b.height),'black'); c.paste(a,(0,0)); c.paste(b,(0,a.height)); c.save(f'{S}/{o}.png')
P
}
# pair : two overlapping boxes, A (default colour) and B (red); leaves B current
pair() { m 449 57 515 114; sleep 2; d 909,462,1 sleep:2 150,130,1 sleep:2 320,300,1 sleep:4 909,462,1 sleep:2 240,200,1 sleep:2 420,370,1 sleep:4; m 449 57 492 114; sleep 2; d f sleep:2 160,400,1 sleep:4; }
# op Y : A current, choose the operation at menu height Y, then B, OK
op() { d 564,471,1 sleep:2; m 344 57 347 141 430 141 430 $1; sleep 3; d 564,447,1 sleep:2 570,699,1 sleep:5; }
# clear : delete the two boxes of a pair
clear2() { d 564,447,1 sleep:2 d sleep:2 160,400,1 sleep:3 564,447,1 sleep:2 d sleep:2 160,400,1 sleep:3; }
exitr() { xdotool mousemove 190 36; sleep .5; xdotool mousedown 3; sleep 1.5; xdotool mousemove 215 94; sleep 1; xdotool mouseup 3; sleep 5; }
# render NAME : from the four views, render, photograph, back to the four views
render() { d q sleep:7 804,519,1; sleep ${R:-30}; shot $1; exitr; d 644,519,1 sleep:6; }
