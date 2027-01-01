# make.py - one function per drawing. batch(names) draws, saves, exports and pictures each
def OPT(t,item,nth,q): s.home(); s.opt(t,nth=nth,item=item,**{f'q{i+1}':v for i,v in enumerate(q) if v is not None})
def LN(t=1,p=1,l=1): OPT('LINES','Options',0,(t,p,l))
def CI(t=1,p=1,l=1): OPT('CIRCLES','Options',0,(t,p,l))
def AR(t=1,p=1,l=1): OPT('ARCS','Options#2',0,(t,p,l,20))
def TX(h=8,w=4,feed=-1,a=0,sl=0,p=1,l=5,f=1): OPT('TEXT','Options',0,(h,w,feed,a,sl,p,l,f))
def DM(arrow=1,h=5,wd=3,dec=2,p=3): OPT('DIMS','Options',0,(arrow,'B',5,6,h,p,wd,1,1,0,dec))
def HA(t=1,p=2,wd=3,a=45,l=4): OPT('AREAS','Options',0,(t,p,wd,a,l))
def SY(name='GATE',xs=1,ys=1,a=0,l=2): OPT("SYM's",'Options',0,(name,xs,ys,a,l))
def SC(n): OPT('OPTIONS','Ruler Scale',0,(n,))
def ORG(x,y): OPT('OPTIONS','Datum Origin',0,(x,y))
def SHEET(n): OPT('OPTIONS','Sheet Size',0,(n,))
def line(a,b): s.line(a,b)
def cmd(t,i,*p,nth=0):
    s.home(); s.menu(t,i,nth)
    for q in p:
        if isinstance(q,tuple): s.at(q); s.still(.2)
        elif q.startswith('!'): s.key(q[1:]); time.sleep(.3); s.still(.3)
        else: s.type(q); time.sleep(.2); s.still(.3)
        s.nag()
def done(): s.home()
A,B=(50,50),(150,100)
def base(): line(A,B)
def ab(): base(); line((50,100),(150,50))
def negative():
    s.home(); s.menu('LINES','2 points'); s.at((50,50)); s.type('x-100\n'); time.sleep(.2); s.type('y-80\n'); time.sleep(.2); s.key('d'); time.sleep(.5); s.right(); s.home()
def levels(l,on=True):
    base(); LN(1,1,2); line((50,120),(150,120)); LN()
def leveloff():
    levels(2); s.home(); s.menu('LEVELS','Set Levels'); time.sleep(.5); s.sync(); s.click(140,391); time.sleep(.5); shot('lev'); s.sync(); s.click(530,423); time.sleep(.5); s.home()
def levelson():
    s.home(); s.menu('LEVELS','Set Levels'); time.sleep(.5); s.sync(); s.click(140,391); time.sleep(.5); s.sync(); s.click(530,423); time.sleep(.5); s.home()
def sq(): LN(); cmd('LINES','Rectangle',(50,50),(110,110)); done()
def hatch(**k): sq(); HA(**k); cmd('AREAS','Hatch Area',(80,50),'!F8'); done(); HA()
def circ(c=(100,100),r=40): cmd('CIRCLES','Circle',c,(c[0]+r,c[1])); done()
def txt(t='Test',at=(50,50),**k): TX(**k); cmd('TEXT','Input',at,t+'\n'); done(); TX()
def imp(f,**k):
    TX(**k); cmd('TEXT','Import',(50,150),'C:\\'+f+'\n'); time.sleep(1); print('   import:',s.show()); done(); TX()
def dim(a,b,c,**k): DM(**k); cmd('DIMS','Line Dims',a,b,c); done(); DM()
def sym(**k): SY(**k); cmd("SYM's",'Draw',k.get('name','GATE')+'\n',(100,100)); done(); SY()
def many():
    LN(); CI()
    circ((20,20),5); line((15,32),(25,32))
    for n,st,ang,c1,c2 in ((19,20,0,(10,10),(30,34)),(7,32,90,(5,5),(410,34))):
        OPT('BOX_EDIT','Lin Repeat',0,(n,st,ang)); cmd('BOX_EDIT','Box Copy',c1,c2,(20,20),(20,20)); s.still(1); print('   ',s.ask()); s.yes(60); s.home()
    OPT('BOX_EDIT','Lin Repeat',0,(0,))
D_ = {}
def d(name): 
    def f(fn): D_[name]=fn; return fn
    return f
D_.update({
 'base-line':base,
 'line-pen2':lambda:(LN(1,2),base(),LN()),
 'line-type3':lambda:(LN(3),base(),LN()),
 'line-level7':lambda:(LN(1,1,7),base(),LN()),
 'line-reversed':lambda:line(B,A),
 'line-shifted':lambda:(base(),cmd('LINES','Shift a Line',(100,75),(100,75),(110,85)),done()),
 'line-erased':lambda:(base(),cmd('LINES','Erase a Line',(100,75),'y'),done()),
 'two-lines':ab,
 'two-lines-swapped':lambda:(line((50,100),(150,50)),base()),
 'two-lines-one-erased':lambda:(ab(),cmd('LINES','Erase a Line',(70,60),'y'),done()),
 'node-cross':lambda:(ab(),cmd('NODES','Node Lin-Lin',(70,60),(70,90),'n'),done()),
 'line-decimals':lambda:line((50.125,50.375),(150.625,100.875)),
 'line-negative':lambda:negative(),
 'line-far':lambda:(SHEET(0),line((50,50),(1100,800))),
 'line-scale-1000':lambda:(SC(1000),line((50000,50000),(150000,100000))),
 'line-scale-0.1':lambda:(SC(0.1),line((5,5),(15,10))),
 'sheet-a0':lambda:(SHEET(0),base()),
 'sheet-a4':lambda:(SHEET(4),base()),
 'levels-both-on':lambda:levels(2),
 'levels-one-off':leveloff,
 'parallel':lambda:(base(),OPT('LINES','Options',1,(1,1,1,5)),cmd('LINES','Parallel',(100,75),'!F8','!F10',nth=1),done()),
 'square':sq,
 'circle':circ,
 'circle-radius45':lambda:circ(r=45),
 'part-circle-over-0':lambda:(cmd('CIRCLES','Part Circ',(100,100),(120,65.359),(120,134.641)),done()),
 'arc-upper':lambda:(cmd('ARCS','Arcs',(140,100),(60,100),(100,140)),done()),
 'arc-lower':lambda:(cmd('ARCS','Arcs',(140,100),(60,100),(100,60)),done()),
 'text-base':txt,
 'text-height16':lambda:txt(h=16),
 'text-width8':lambda:txt(w=8),
 'text-angle90':lambda:txt(a=90),
 'text-slant15':lambda:txt(sl=15),
 'text-font2':lambda:txt(f=2),
 'text-font3':lambda:txt(f=3),
 'text-accents':lambda:imp('ACC.TXT'),
 'text-three-lines':lambda:imp('THREE.TXT'),
 'text-three-lines-feed20':lambda:imp('THREE.TXT',feed=20),
 'text-long':lambda:txt(('0123456789'*12),(20,50),h=5,w=3),
 'text-empty':lambda:txt(''),
 'label':lambda:(cmd('TEXT','Label',(50,50),(90,90),'Label\n'),done()),
 'balloon':lambda:(cmd('TEXT','Balloon',(50,50),(90,90),'7\n'),done()),
 'dim-level':lambda:dim((50,50),(150,50),(150,80)),
 'dim-upright':lambda:dim((50,50),(50,130),(80,130)),
 'dim-slant':lambda:dim((50,50),(130,110),(112,134)),
 'dim-reversed':lambda:dim((150,50),(50,50),(50,80)),
 'dim-arrow3':lambda:dim((50,50),(150,50),(150,80),arrow=3),
 'dim-decimals0':lambda:dim((50,50),(150,50),(150,80),dec=0),
 'dim-text10':lambda:dim((50,50),(150,50),(150,80),h=10),
 'hatch':hatch,
 'hatch-spacing6':lambda:hatch(wd=6),
 'hatch-angle135':lambda:hatch(a=135),
 'hatch-pen5':lambda:hatch(p=5),
 'hatch-type3':lambda:hatch(t=3),
 'hatch-erased':lambda:(hatch(),cmd('AREAS','Erase  Hatch' if False else 'Erase Hatch',(80,50),'y'),done()),
 'symbol':sym,
 'symbol-turned90':lambda:sym(a=90),
 'symbol-scale2x1':lambda:sym(xs=2),
 'symbol-mirrored':lambda:sym(xs=-1),
 'many':many,
 'line-origin-moved':lambda:(LN(),ORG(20,10),line((30,40),(130,90))),
})
ORDER=list(D_)
def batch(names):
    for n in names:
        print('--',n,flush=True); s.nag(); s.home(); s.clear(); D_[n](); s.home(); sheet()
        save(n,'N%02d'%(ORDER.index(n)+1))
        if n.startswith('sheet-') or n=='line-far': SHEET(3)
        if n=='levels-one-off': levelson()
        if n.startswith('line-scale'): SC(1)
        if n=='line-origin-moved': ORG(0,0)
def ownsym():
    LN();     line((20,20),(60,40)); s.home(); s.menu("SYM's",'Save'); 
    for p in ((10,10),(70,50),(20,20)): s.at(p); time.sleep(.3); print('  ',s.show()[-90:])
    s.key('n'); time.sleep(1); print('  ',s.show()[-90:]); s.type('ONE\n'); time.sleep(1.5); print('  ',s.show()[-90:]); s.still(.5); s.home()
    s.clear(); SY('ONE',1,1); cmd('SYM\'s','Draw','ONE\n',(100,100)); done(); SY()
D_['symbol-own-line']=ownsym; ORDER.append('symbol-own-line')
