"""the bearing stand for the film: every step is a function named after its line in the script"""
from ck import *
from export import want
import time
class St:
    KX=3.41; KY=3.41; X0=121; Y0=744
s_px=lambda x,y:(St.X0+St.KX*x,St.Y0-St.KY*y)
def scale(s,w,h):
    """finds the sheet's border on the screen, so that clicks can be given in millimetres"""
    a=np.asarray(grab()).astype(int); m=a.max(2)-a.min(2)>150; m[:29]=0; m[743:]=0; m[:,:122]=0; m[:,1023:]=0; y,x=np.nonzero(m)
    St.KX=(x.max()-x.min())/w; St.KY=(y.max()-y.min())/h; St.X0=x.min(); St.Y0=y.max(); print('scale',St.KX,St.KY,St.X0,St.Y0); s.px=s_px
def go_to(s,q):
    """brings the crosshair to a pixel. Among white marks it can't be seen, so it is found in a clear place nearby first"""
    for k in range(6):
        s.move(*q); p=cross()
        if p and math.hypot(p[0]-q[0],p[1]-q[1])<1.6: return
        if p is None:
            for d in ((45,-45),(-45,-45),(45,45),(-45,45)):
                s.put(q[0]+d[0],q[1]+d[1]); time.sleep(.1); r=cross()
                if r: s.x,s.y=r; s.fx=s.fy=0; s.put(*q); time.sleep(.1); return
    raise Problem(f'crosshair at {cross()}, wanted {q}: '+s.prompt())
def at(s,x,y):
    """clicks a place, given in millimetres"""
    go_to(s,s.px(x,y)); s.pause(); s.press(); time.sleep(.2)
    if 'press RETURN' in s.prompt() and 'done' not in s.prompt(): m=s.prompt(); s.key('Return'); raise Problem(m+f' at {x},{y}')
def pick(s,*p):
    s.f('1')
    for q in p: at(s,*q)
    s.key('Return'); time.sleep(.3)
def glide(s,x,y):
    """moves without looking, for when a rubber band hides the crosshair"""
    x0,y0=s.x,s.y; t=(.16+.16*math.log2(1+math.hypot(x-x0,y-y0)/14))/s.speed; n=max(8,int(t/.02))
    for i in range(1,n+1): e=(1-math.cos(math.pi*i/n))/2; s.put(x0+(x-x0)*e,y0+(y-y0)*e); time.sleep(t/n)
def window(s,a,b): s.f('3'); time.sleep(.15); at(s,*a); glide(s,*s.px(*b)); time.sleep(.25); s.press(); time.sleep(.4)
C=(80,149,0)
def string(s,*p): s.go('112'); s.xyz(*[(x,y,0) for x,y in p]); s.home()
def lines(s,*p):
    s.go('111')
    for a,b in p: s.xyz((*a,0),(*b,0))
    s.home()
def style(s,lev,col,typ): s.ltype(typ); s.color(col); s.level(lev)
def sheet(s): s.go('1172'); s.t(240,190); s.xyz((0,0,0)); s.home(); s.auto(); s.key('Control_L+r'); time.sleep(.5); scale(s,240,190)
# front
def circles(s): s.circle(C,30); s.circle(C,15); s.home()
def hole(s): s.circle((102.5,149,0),3); s.home(); s.go('432'); pick(s,(102.5,152)); s.t(5); s.xyz(C); s.t(30); time.sleep(.5)
def undo(s): s.key('Alt_L+i'); time.sleep(.6); s.xyz(C); s.t(60); time.sleep(.5); s.home()
def foot(s): string(s,(80,109),(20,109),(20,94),(80,94))
def tangent(s): s.go('1141'); at(s,50.6,155); s.xyz((46,109,0)); time.sleep(.3); s.home()
# half of the top
def top(s): string(s,(80,68),(20,68),(20,8),(80,8))
def round_(s): s.go('1611'); s.t(10); at(s,20,50); at(s,50,68); at(s,20,25); at(s,50,8); s.home()
def boss(s): string(s,(80,63),(50,63),(50,13),(80,13)); lines(s,((50,48),(46,48)),((46,48),(46,28)),((46,28),(50,28))); s.circle((32,38,0),6); s.home()
def hidden(s): style(s,2,5,2); lines(s,((26,94),(26,109)),((38,94),(38,109)),((122,94),(122,109)),((134,94),(134,109)),((77,164),(77,179)),((83,164),(83,179)),((65,13),(65,63)),((95,13),(95,63)))
def mirror(s): s.go('452'); window(s,(12,3),(80.8,184)); s.f('2'); s.xyz(C); time.sleep(.5); s.home()
def oil(s): style(s,1,1,1); s.circle((80,38,0),3); s.home()
def centres(s):
    style(s,2,4,3); s.circle(C,22.5); lines(s,((80,90),(80,184)),((44,149),(222,149)),((80,4),(80,72)),((16,38),(142,38)))
# section
def lower(s): style(s,1,1,1); string(s,(158,94),(218,94),(218,109),(198,109),(198,119),(213,119),(213,134),(163,134),(163,119),(178,119),(178,109),(158,109),(158,94))
def upper(s): string(s,(163,134),(163,164),(163,179),(185,179),(185,164),(163,164)); s.go('452'); window(s,(161,131),(186.5,181)); s.f('2'); s.xyz((188,149,0)); time.sleep(.4); s.home(); lines(s,((185,164),(191,164)),((185,179),(191,179)))
def rough(s): style(s,3,6,4); lines(s,((158,91),(218,91)),((160,137),(216,137)),((160,161),(216,161)),((160,119),(160,137)),((216,119),(216,137)),((160,161),(160,179)),((216,161),(216,179)))
def hatchbox(s,space=None):
    s.go('351'); time.sleep(.6)
    if space: s.dlg(790,482); s.key('End'); [s.key('BackSpace') for _ in range(9)]; s.type(str(space)); s.dlg(782,305); time.sleep(.3)
def hatch1(s): style(s,4,2,1); hatchbox(s,3); window(s,(150,86),(222,136)); time.sleep(.5)
def hatch2(s):
    s.key('Return'); time.sleep(.6)
    for b in ((187.5,182),(216,182)): window(s,(161.5 if b[0]<200 else 189,162.5),b); time.sleep(.2); s.key('Return'); time.sleep(.5)
    s.home()
# sizes
def field(s,x,y,v): s.dlg(x,y); s.key('End'); [s.key('BackSpace') for _ in range(12)]; s.type(str(v))
def entry(s,name,i): x,y=LIST[name]; s.dlg(x,y); time.sleep(.3); s.dlg(x-90,y+16*(i+1)); time.sleep(.2)
def page(s,p): s.dlg(742,PAGE[p]); time.sleep(.15)
def setup(s):
    style(s,5,3,1); s.go('39'); time.sleep(.5); entry(s,'round',0); page(s,'text'); field(s,485,332,5); field(s,485,455,4); s.dlg(812,257); time.sleep(.3); s.home()
def dim(s,kind,*p): s.go(kind); [s.xyz(*[(*q,0) for q in d]) for d in p]; s.home()
def level_dims(s): dim(s,'311',((20,94),(140,94),(92,87)),((32,38),(128,38),(92,77)),((163,179),(213,179),(200,186)))
def upright_dims(s): dim(s,'312',((20,94),(50,149),(8,124)),((218,94),(218,109),(229,101)),((140,8),(140,68),(146,52)))
def radius(s): s.go('314'); at(s,22.93,10.93+0); s.xyz((10,7,0)); s.home()
def ring(s): s.go('316'); at(s,80-22.5*.866,149+11.25); s.xyz((40,168,0)); s.home(); s.go('316'); at(s,80+30*.94,149-10.26); s.xyz((126,132,0)); s.home()
def bore(s):
    s.go('39'); time.sleep(.5); entry(s,'round',2); page(s,'tol'); entry(s,'tol',2); s.dlg(345,360); field(s,597,322,0.05); field(s,597,341,0); s.dlg(812,257); time.sleep(.3); s.home()
    s.go('316'); at(s,80+15*.866,149+7.5); s.xyz((124,166,0)); s.home()
def words_(s): s.color(1); note(s,'BEARING STAND, CAST IRON\nMACHINE FOOT, BORE, ENDS\nPHANTOM: ROUGH CASTING\nNECK 20 THICK, 68 AT FOOT\nHOLES 2 X 12, 6 X 6, OIL 6\nCORNERS R10',(163,58,0))
def clean(s): s.key('Control_L+r'); time.sleep(.5)
SHEET=(sheet,circles,hole,undo,foot,tangent,top,round_,boss,hidden,mirror,oil,centres,lower,upper,hatch1,hatch2,rough,setup,level_dims,upright_dims,radius,ring,bore,words_)
def run(s,F,lap=None):
    for f in F:
        t=time.time(); f(s); print('%-12s %5.1f'%(f.__name__,time.time()-t),flush=True)
# the body: x across, y from front to back, z up. In the front view the depth is minus y
def view(s,n): s.key('Alt_L+v'); time.sleep(.2); s.t(n); time.sleep(.5)
def slab(s): s.go('1172'); s.t(120,60); s.xyz((0,0,0)); s.home(); s.auto(); s.key('Control_L+r'); time.sleep(.5); scale(s,120,60)
def corners(s):
    s.go('1611'); s.t(10)
    for a,b in (((0,30),(30,0)),((90,0),(120,30)),((120,30),(90,60)),((30,60),(0,30))): at(s,*a); at(s,*b)
    s.home(); s.circle((12,30,0),6); s.circle((108,30,0),6); s.home()
B=(60,55,-5)
def pull(s): s.go('413'); s.f('7'); s.f('1'); time.sleep(.2); s.t(1,0,0,15); time.sleep(.5); s.home()
def look(s): view(s,7); s.auto(); s.key('Control_L+r'); time.sleep(.5)
def front(s): s.color(4); view(s,2); s.circle(B,30); s.auto(); s.key('Control_L+r'); time.sleep(.5); scale(s,120,85); s.circle(B,15); s.home()
def ring3(s): s.color(2); s.circle((82.5,55,-5),3); s.home(); s.go('432'); pick(s,(82.5,58)); s.t(5); s.xyz(B); s.t(60); time.sleep(.5); s.home()
def back(s): s.go('413'); window(s,(28,22),(92,88.3)); s.t(1,0,0,-50); time.sleep(.5); s.home()
def neck(s): s.color(5); s.go('1141'); at(s,30.65,61); s.xyz((26,15,-5)); time.sleep(.3); s.home(); s.go('452'); pick(s,(28,36)); s.f('2'); s.xyz(B); time.sleep(.4); s.home()
def neck2(s):
    s.go('411'); pick(s,(27.6,33),(92.4,33)); s.t(0,0,-15); time.sleep(.4); s.home()
    s.go('413'); pick(s,(27.6,33),(92.4,33)); s.t(1,0,0,-20); time.sleep(.4); s.home()
def axo(s): view(s,8); s.auto(); s.key('Control_L+r'); time.sleep(.5)
def oil3(s): s.color(2); s.circle((60,30,85),3); s.home()
def edges(s): s.color(4); s.go('111'); s.xyz((38.8,76.2,-5),(38.8,76.2,-55),(81.2,33.8,-5),(81.2,33.8,-55)); s.home()
def four(s): s.go('651'); s.f('1'); time.sleep(.3); s.dlg(90,47); time.sleep(.8); s.dlg(300,250); time.sleep(1); s.home()
def fit(s): s.key('Alt_L+a'); time.sleep(.5); s.key('Return'); time.sleep(1); s.home()
BODY=(slab,corners,pull,look,front,ring3,back,edges,neck,neck2,oil3)

import json
from export import out
def reset(s): style(s,1,1,1)
def start(s): s.t('empty'); time.sleep(1.5); s.home()
def again(s): s.new(''); reset(s); slab(s)
def seven(s): time.sleep(2/s.speed); look(s)
def keep(s): s.save('stand'); out(s,'stand')
def keep3(s): s.save('stand3d')
FILM=dict(a3=(start,),b1=(sheet,),b2=(circles,),b5=(foot,),b6=(tangent,),c1=(top,),c2=(round_,),c3=(boss,clean),c5=(mirror,),c4=(hidden,),c6=(oil,),b3=(hole,),b4=(undo,),c7=(centres,clean),d1=(lower,),d2=(upper,),d3=(hatch1,),d4=(hatch2,),d5=(rough,clean),
  e1=(setup,),e2=(level_dims,),e3=(upright_dims,),e4=(radius,ring),e5=(bore,),e6=(words_,clean),e7=(keep,),
  f1=(again,),f2=(corners,),f3=(pull,look),f4=(front,ring3),f5=(back,),f6=(edges,),f7=(neck,neck2,clean),f8=(look,),f9=(axo,seven),g1=(four,),g2=(fit,oil3),g3=(keep3,))
def play(s,first=None,shots=True):
    """plays the film's steps, writes how long each line takes, and takes a picture after each"""
    L={}; go=first is None
    for k,F in FILM.items():
        go=go or k==first
        if not go: continue
        t=time.time(); [f(s) for f in F]; L[k]=round(time.time()-t,1); print(k,L[k],flush=True); json.dump(L,open(D+'/times.json','w'))
        if shots: grab().save(f'{D}/shots/L_{k}.png')

class Log(Studio):
    """the hand, but it writes down when every key, value and click happens"""
    def __init__(s,*a,**k): super().__init__(*a,**k); s.ev=[]
    def note_(s,*w): s.ev.append([round(time.time(),3),*map(str,w)])
    def go(s,k): s.note_('go',k); return super().go(k)
    def f(s,k): s.note_('f',k); return super().f(k)
    def t(s,*v): s.note_('t',*v); return super().t(*v)
    def press(s,b=1): s.note_('press',round(s.x),round(s.y)); return super().press(b)
    def key(s,k): s.note_('key',k) if '+' in k or k in('Return','Escape') else None; return super().key(k)
