"""d.py NAME... - draws our small test drawings, one function each, and saves each part as NAME"""
import sys
from ck import *
POSM='1 CURSOR 2 POINT 3 ENDENT 4 CENTER 5 INTRSC 6 ALONGL 7 POLAR 8 DELTA 9 KEY-IN'
def p(s,t=''): time.sleep(.3); print('  ',t,'|',' '.join(s.menu()).replace(POSM,'POS'),'|',s.prompt())
def base(s): s.line((20,20,0),(100,60,0)); s.home()
def view(s,n): s.home(); s.key('Alt_L+v'); time.sleep(.2); s.t(n); time.sleep(.5); s.home()
def allsel(s): s.f('7'); time.sleep(.25); s.f('1'); time.sleep(.35)
def xf(s,m): s.go(m); allsel(s)
def attr(kind,v,back):
    def f(s): getattr(s,kind)(v); base(s); getattr(s,kind)(back)
    return f
def two(s): s.line((20,20,0),(100,60,0)); s.line((20,60,0),(100,20,0)); s.home()
D={}
def d(f): D[f.__name__.replace('_','-')]=f; return f
D['line-one']=base
D['line-c4']=attr('color',4,1); D['line-w5']=attr('width',5,1); D['line-pen']=attr('pen',3,1); D['line-das']=attr('ltype',2,1); D['line-lv2']=attr('level',2,1)
for n,a,b in(('line-d25',(20,20,25),(100,60,25)),('line-neg',(-120,-80,0),(-40,-40,0)),('line-big',(0,0,0),(100000,50000,0)),('line-tny',(20,20,0),(20.001,20.0005,0)),('line-frc',(20.125,20.333333,0),(100.7,60.000001,0))):
    D[n]=(lambda a,b:lambda s:(s.line(a,b),s.home()))(a,b)
D['two-line']=two
@d
def two_del(s): two(s); s.go('811'); s.at(30,25); s.key('Return'); time.sleep(.4); p(s,'deleted'); s.home()
@d
def two_grp(s): two(s); s.go('251'); s.t('PAIR'); time.sleep(.3); s.sel((30,25),(30,55)); p(s,'group'); s.home()
@d
def trim(s): two(s); s.go('211'); s.at(30,25); s.at(30,55); p(s,'trim'); s.home()
@d
def move(s): base(s); xf(s,'411'); s.t(10,30,0); p(s,'move'); s.home()
@d
def turn(s): base(s); xf(s,'431'); s.xyz((20,20,0)); s.t(30); p(s,'turn'); s.home()
@d
def scale(s): base(s); xf(s,'441'); s.xyz((20,20,0)); s.t(2); p(s,'scale'); s.home()
@d
def copy3(s): base(s); xf(s,'412'); s.t(3); s.t(0,20,0); p(s,'copy'); s.home()
@d
def mirror(s): base(s); xf(s,'452'); s.f('2'); time.sleep(.2); s.xyz((110,0,0)); p(s,'mirror'); s.home()
@d
def many(s):
    s.line((0,0,0),(4,3,0)); s.home(); xf(s,'412'); s.t(19); s.t(8,0,0); p(s,'row'); s.home(); time.sleep(.5)
    xf(s,'412'); s.t(19); s.t(0,7,0); time.sleep(3); p(s,'grid'); s.home()
@d
def point1(s): s.go('141'); s.xyz((60,40,0)); s.home()
@d
def circle1(s): s.circle((60,40,0),20); s.home()
@d
def circ_z25(s): s.circle((60,40,25),20); s.home()
@d
def circ_v2(s): view(s,2); s.circle((60,40,0),20); s.home(); view(s,1)
@d
def arc1(s): s.arc((60,40,0),20,0,90); s.home()
@d
def arc_x0(s): s.arc((60,40,0),20,270,45); s.home()
@d
def ellip1(s): s.go('171'); s.t(30,15,30,0,360); s.xyz((60,50,0)); s.home()
def run(s,m,pts,*after):
    s.go(m); s.xyz(*pts); s.key('Return'); time.sleep(.3)
    for a in after: s.f(a); time.sleep(.2)
    s.home()
D['ply-open']=lambda s:run(s,'151',((20,20,0),(60,60,0),(100,20,0)))
D['ply-clos']=lambda s:(s.go('1522'),s.t(40,30),s.xyz((20,20,0)),s.home())
D['pgon-out']=lambda s:run(s,'1841',((20,20,0),(100,20,0),(60,70,0)))
def pfil(s): s.go('1842'); s.t(4); s.xyz((20,20,0),(100,20,0),(60,70,0)); s.key('Return'); time.sleep(.3); s.home()
D['pgon-fil']=pfil
K=((10,20,0),(30,50,0),(50,20,0),(70,50,0))
D['spl-open']=lambda s:run(s,'191',K,'11')
D['spl-clos']=lambda s:run(s,'193',((20,40,0),(40,60,0),(60,40,0),(40,25,0)))
@d
def box3d(s): s.go('1172'); s.t(40,30); s.xyz((20,20,0)); s.home(); xf(s,'413'); s.t(1); s.t(0,0,20); p(s,'join'); s.home(); view(s,7); s.auto()
def corner(s): s.line((20,20,0),(100,20,0)); s.line((20,20,0),(20,80,0)); s.home()
D['corner']=corner
@d
def fillet(s): corner(s); s.go('1611'); s.t(15); s.at(60,20); s.at(20,55); p(s,'fillet'); s.home()
@d
def chamfer(s): corner(s); s.go('162'); s.t(15,15); s.at(60,20); s.at(20,55); p(s,'chamfer'); s.home()
def text(**k):
    def f(s,t='CADKEY 123',at=(60,50,0)):
        back={'height':8,'angle':0,'slant':0,'font':'BOX','LL':1,'underline':1}
        if k: detail(s,'text',**k)
        note(s,t,at)
        if k: detail(s,'text',**{('LL' if n=='CC' else n):back['LL' if n=='CC' else n] for n in k})
    return f
D['txt-one']=text(); D['txt-h12']=text(height=12); D['txt-a45']=text(angle=45); D['txt-bold']=text(font='BOLD'); D['txt-slnt']=text(slant=15); D['txt-cc']=text(CC=1); D['txt-und']=text(underline=1)
D['txt-long']=lambda s:text()(s,'The quick brown fox jumps over the lazy dog 0123456789 times',(5,60,0))
D['txt-3ln']=lambda s:text()(s,'first line\nsecond line\nthird line',(40,80,0))
def alt(s,n):
    s.raw('Alt_L',1); time.sleep(.05)
    for c in str(n): s.key('KP_'+c)
    s.raw('Alt_L',0); time.sleep(.15)
@d
def txt_acc(s):
    s.go('321'); time.sleep(.3)
    for n in(142,153,154,132,148,129,225,130,248,241): alt(s,n)
    p(s,'typed'); s.f('6'); time.sleep(.2); s.xyz((40,50,0)); s.home()
def dimh(s): base(s); s.go('311'); s.xyz((20,20,0),(100,60,0),(60,8,0)); s.home()
D['dim-h']=dimh
@d
def dim_th5(s): detail(s,'text',dheight=5); dimh(s); detail(s,'text',dheight=8)
@d
def dim_dec1(s): choose(s,'dim','round',1); dimh(s); choose(s,'dim','round',3)
def ang(s):
    s.line((20,20,0),(100,20,0)); s.line((20,20,0),(80,70,0)); s.home(); s.go('315'); s.at(70,20); s.at(50,45); s.at(70,38); s.f('1'); time.sleep(.3); p(s,'ang'); s.xyz((75,38,0)); s.home()
D['dim-ang']=ang
@d
def ang_tol(s):
    def tm(i): s.go('39'); time.sleep(.6); s.dlg(742,489); time.sleep(.4); s.dlg(667,432); time.sleep(.4); s.dlg(577,448+16*i); time.sleep(.3); s.dlg(812,257); time.sleep(.3); s.home()
    tm(1); ang(s); tm(0)
def dialog_value(s,f,v):
    s.dlg(*dict(angle=(790,458),space=(790,482))[f]); s.key('End'); [s.key('BackSpace') for _ in range(9)]; s.type(str(v))
def hatch(angle=45,space=4,mat=None,hole=False):
    def f(s):
        s.go('1172'); s.t(50,40); s.xyz((20,20,0))
        if hole: s.circle((45,40,0),10)
        s.home(); s.go('351'); time.sleep(.8)
        if mat: s.dlg(*mat)
        dialog_value(s,'angle',angle); dialog_value(s,'space',space)
        grab().save(D_+'/shots/hatchbox.png')
        s.dlg(782,305); time.sleep(.4); s.sel((45,20),(70,40),(45,60),(20,40),*([(55,40)] if hole else [])); time.sleep(.6); p(s,'hatch'); s.home()
    return f
D_=os.path.expanduser('~/work/cadkey-light')
D['rect']=lambda s:(s.go('1172'),s.t(50,40),s.xyz((20,20,0)),s.home())
D['hat-base']=hatch(); D['hat-a0']=hatch(angle=0); D['hat-s8']=hatch(space=8); D['hat-hole']=hatch(hole=True); D['hat-m6']=hatch(mat=(634,433))
def twolv(s):
    s.line((20,20,0),(100,20,0)); s.home(); s.level(2); s.line((20,50,0),(100,50,0)); s.home(); s.level(1)
D['two-lv']=twolv
@d
def lvl_off(s): twolv(s); s.go('663'); s.t(2); time.sleep(.4); p(s,'hidden'); s.home()
@d
def view7(s): base(s); view(s,7)
@d
def pat_two(s):
    for at,f,a,g in(((20,20,0),1,0,''),((120,60,0),2,30,'second')):
        s.go('522'); time.sleep(.2); s.t('plate'); time.sleep(.3); s.f('2'); time.sleep(.3)
        if g: s.t(g)
        else: s.key('Return')
        time.sleep(.3); p(s,'level?'); s.f('1'); time.sleep(.3); s.t(f); time.sleep(.2); s.t(a); time.sleep(.3); p(s,'pos?'); s.xyz(at); time.sleep(.8); p(s,'placed'); s.home()
def putline(s,at,f=1,a=0): s.go('522'); s.t('oneline'); time.sleep(.3); s.f('2'); time.sleep(.2); s.key('Return'); s.f('1'); time.sleep(.2); s.t(f,a); s.xyz(at); time.sleep(.5); p(s,'placed'); s.home()
@d
def pat_one(s): putline(s,(20,20,0))
@d
def pat_nest(s):
    putline(s,(20,20,0)); s.circle((60,40,0),10); s.home(); s.go('521'); allsel(s); s.xyz((20,20,0)); s.t('nest'); time.sleep(.6); p(s,'pattern saved')
    s.new(''); s.go('522'); s.t('nest'); time.sleep(.3); s.f('2'); time.sleep(.2); s.key('Return'); s.f('1'); time.sleep(.2); s.t(1,0); s.xyz((40,50,0)); time.sleep(.5); p(s,'nest placed'); s.home()
if __name__=='__main__':
    s=Studio(speed=float(os.environ.get('SPEED','6')))
    for n in sys.argv[1:]:
        if os.path.exists(D_+'/c/prt/'+n.upper()+'.PRT'): print(n,'exists'); continue
        print(n)
        try:
            if not n.startswith('unit-'): s.new('')
            D[n](s); s.home(); s.key('Control_L+r'); time.sleep(.5); grab().save(D_+'/shots/'+n+'.png'); s.save(n)
        except Problem as e: print('PROBLEM',n,e); grab().save(D_+'/shots/problem-'+n+'.png'); break
    s.close()
