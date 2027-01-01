import sys,os,time,subprocess; sys.path.insert(0,os.path.expanduser('~/work/input-cad-c64/scripts'))
from c import *
S={}
def reset(): S.clear(); S.update(thick=False,type=0,cx=80,cy=80,r=42,sw=0,ew=1023,mark=False,obj=1)
def begin():
    "fresh main menu from the snapshot, then the drawing screen"
    reset(); fresh(); k('z'); waitfor('FREIER'); k('RET'); w(.4)
def attrs(thick,type):
    if thick!=S['thick']: k('DOWN' if thick else 'UP'); S['thick']=thick
    d=(type-S['type'])%8
    if d: k('DOT*%d'%d); S['type']=type
def lines(segs,thick=False,type=0):
    "line mode; segs = [(x1,y1,x2,y2),...]"
    k('F1')
    for x1,y1,x2,y2 in segs:
        pt(x1,y1); pt(x2,y2); attrs(thick,type); k('RET'); w(.1)
    k('STOP'); w(.2)
def rect(x1,y1,x2,y2,thick=False,type=0):
    k('F1','r'); pt(x1,y1); pt(x2,y2); attrs(thick,type); k('RET'); w(.2); k('STOP'); w(.2)
def steps(n,up,down):
    "move a value by n using the 8 step (left arrow) and single steps"
    key=up if n>0 else down; n=abs(n)
    if n>=8: k('STEP'); k('%s*%d'%(key,n//8)); k('STEP')
    if n%8: k('%s*%d'%(key,n%8))
    w(.05)
def circle(cx,cy,r=42,sw=0,ew=1023,mark=False,thick=False,type=0):
    "centre by cursor keys (the circle keeps its own centre, 80;80 at start)"
    k('F1','k'); steps(cx-S['cx'],'RIGHT','LEFT'); steps(cy-S['cy'],'DOWN','UP')
    steps(r-S['r'],'PLUS','MINUS')
    for key,val,up,dn in (('sw',sw,'s','SHS'),('ew',ew,'e','SHE')):
        d=(val-S[key]+512)%1024-512
        if d: steps(d,up,dn)
    S.update(cx=cx,cy=cy,r=r,sw=sw,ew=ew); k('RET'); w(.3); attrs(thick,type)
    if mark!=S['mark']: k('m'); S['mark']=mark
    k('RET'); w(.6); k('STOP'); w(.3)
def text(x,y,s,wide=False,tall=False,turn=0,codes=None):
    k('F5'); w(.2)
    if codes: [feed(c) for c in codes]
    else: t(s)
    k('RET'); w(.2); at(x,y); k('RET'); w(.2)
    if wide!=S.get('tw',False): k('RIGHT' if wide else 'LEFT'); S['tw']=wide
    if tall!=S.get('tt',False): k('DOWN' if tall else 'UP'); S['tt']=tall
    d=((turn-S.get('turn',0))//90)%4
    if d: k('DOT*%d'%d); S['turn']=turn
    shot('text'); k('RET'); w(.4); k('STOP'); w(.2)
def tomain():
    k('STOP'); waitfor('FREIER'); k('STOP'); waitfor('HAUPTMENUE')
def setname(name):
    name=name.replace('-',' '); k('n'); w(.2); t(name.ljust(14)[:14]); k('RET'); w(.3)
    if ('NAME: '+name.upper()) not in scr(): raise RuntimeError('name not set: '+scr())
KINDS=['g','l','o','t','i','k','p']
def save(name,kinds=('g',)):
    "from the main menu; name up to 14 characters"
    k('s'); waitfor('DATENART'); setname(name); cur=0
    for kd in kinds:
        i=KINDS.index(kd); k(*(['a']*((i-cur)%len(KINDS)))); cur=i; w(.2)
        k('s'); w(2.0); waitfor('DATENART',80); w(.8)
        if 'FEHLER' in scr(): raise RuntimeError('save error %s %s: %s'%(name,kd,scr()))
    k('STOP'); waitfor('HAUPTMENUE')
def extract(name,kinds=('g',)):
    mon('detach 8'); w(.5); res=[]
    for kd in kinds:
        src='%s.%s'%(name.lower().replace('-',' ').ljust(14),kd); dst='out/%s.%s'%(name.lower().replace(' ','_'),kd)
        if os.path.exists(dst): os.unlink(dst)
        subprocess.run(['c1541','data.d64','-read',src,dst],capture_output=True)
        res.append((kd,os.path.getsize(dst) if os.path.exists(dst) else None))
    return res

def menu(): k('STOP'); waitfor('FREIER')          # drawing screen -> ZEICHNEN
def draw(): k('RET'); w(.5)                       # ZEICHNEN -> drawing screen
def objdef(n,keys):
    menu(); k('o'); waitfor('WAEHLEN')
    if n>1: k('DOWN*%d'%(n-1))
    w(.3); shot('objsel'); k('RET'); w(.8)
    for a in keys: k(a)
    w(.3); shot('objed%d'%n); k('SPACE'); w(.5); k('RET'); waitfor('FREIER'); draw(); S['obj']=n
def place(x,y,n=1):
    setpos(x,y); k('F3'); w(.3)
    d=n-S['obj']
    if d: k('%s*%d'%('DOT' if d>0 else 'COMMA',abs(d))); S['obj']=n
    k('RET'); w(.5); k('STOP'); w(.3)
def delete(x,y):
    k('DEL'); w(.2); at(x,y); k('RET'); w(.6); k('RET'); w(.6); k('STOP'); w(.3)
def move(dx,dy):
    menu(); k('v'); w(.5); steps(dx,'RIGHT','LEFT'); steps(dy,'DOWN','UP'); shot('move'); k('RET'); w(2); waitfor('FREIER',40); draw()
def window(x,y):
    menu(); steps(x,'RIGHT','LEFT'); steps(y,'DOWN','UP'); shot('window'); draw()
def positions(pts):
    k('F1')
    for i,(x,y) in enumerate(pts): at(x,y); k('SH%d'%(i+1))
    k('STOP'); w(.3)
def copyobj(x,y,keys=(),tall=False,n=1):
    "F7: copy the screen frame at x,y into the proposed object number, then the editor"
    k('F7'); w(.8); steps(x-S.get('fx',0),'RIGHT','LEFT'); steps(y-S.get('fy',0),'DOWN','UP'); S.update(fx=x,fy=y); shot('frame')
    if tall: k('SPACE')
    k('RET'); w(1); shot('copysel'); k('RET'); w(1)
    for a in keys: k(a)
    w(.3); shot('objed%d'%n); k('SPACE'); w(.5); k('RET'); waitfor('FREIER'); draw(); S['obj']=n
