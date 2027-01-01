# batch 4: corners, cutting, complex lines, symbols, many
def ell(s): line(s,'40,40','140,40'); line(s,'40,40','40,120')
def corner(s,k,vals):
    ell(s); s.home(); s.keys('ac'); time.sleep(.5); s.box((90,40),(40,80)); time.sleep(.6); s.key(k); time.sleep(.3)
    for key,v in vals: s.key(key); time.sleep(.3); s.type(f'{v}\n'); time.sleep(.3)
    s.key('o'); time.sleep(.6); s.home()
def cross_(s): line(s,'40,80','160,80'); line(s,'100,30','100,140')
def trim(s): cross_(s); s.home(); s.keys('et'); time.sleep(.3); s.box((100,45)); time.sleep(.4); s.pt(140,80); time.sleep(.6); shot('trim'); s.home()
def brk(s): cross_(s); s.home(); s.keys('eb'); time.sleep(.4); s.box((60,80)); time.sleep(.6); s.pt(60,80); time.sleep(.8); s.pt(80,80); time.sleep(.8); s.home()
def one(s): line(s,'40,80','160,80')
def off(s): one(s); s.home(); s.keys('eo'); time.sleep(.5); s.type('10\n'); time.sleep(.5); pick(s,(100,80)); time.sleep(.5); s.pt(100,120); time.sleep(.6); shot('offset'); s.home()
def circ(s): s.home(); s.keys('dcsro'); s.home(); circle(s,'80,80','110,80')
def coff(s): circ(s); s.home(); s.keys('eo'); time.sleep(.5); s.type('10\n'); time.sleep(.5); pick(s,(50,80)); time.sleep(.5); s.pt(20,80); time.sleep(.6); shot('coffset'); s.home()
def cbrk(s): circ(s); s.home(); s.keys('eb'); time.sleep(.4); s.box((50,80)); time.sleep(.6); s.pt(110,80); time.sleep(.8); s.pt(80,110); time.sleep(.8); s.home()
def ext0(s): line(s,'40,80','100,80'); line(s,'160,40','160,140')
def ext(s): ext0(s); s.home(); s.keys('ex'); time.sleep(.5); s.box((160,120)); time.sleep(.4); s.box((95,80)); time.sleep(.5); s.key('a'); time.sleep(.6); shot('ext2'); s.home()
def four(s):
    for a,b in (('40,40','120,40'),('120,40','120,100'),('120,100','40,100'),('40,100','40,40')): line(s,a,b)
def join(s): four(s); s.home(); s.keys('aoj'); time.sleep(.4); s.win('2,2','268,188'); time.sleep(.8); shot('join'); s.key('y') if s.window() else None; time.sleep(.5); s.home()
def poly(s): s.home(); s.keys('doslo'); s.home(); s.keys('dop'); time.sleep(.3); s.xy('40,40','100,120','160,60'); time.sleep(.3); s.home()
def dbl(s): poly(s); s.home(); s.keys('aod'); time.sleep(.6); s.win('2,2','268,188'); time.sleep(.6); s.type('5\n'); time.sleep(.6); s.home()
def two(s): line(s,'40,40','140,40'); line(s,'60,140','200,160')
def tween(s): two(s); s.home(); s.keys('an'); time.sleep(.5); s.box((90,40),(130,150)); time.sleep(.8); s.key('t'); time.sleep(.3); s.type('4\n'); time.sleep(.3); s.key('o'); time.sleep(1); s.home()
def parts(s): box(s,'20,20','40,32'); line(s,'20,20','40,32'); circ2(s)
def circ2(s): s.home(); s.keys('dcsro'); s.home(); circle(s,'25,28','28,28')
def make(s,name,ref,a='2,2',b='268,188'):
    sel(s,'sm',a,b); s.type(name+'\n'); time.sleep(.4); s.xy(ref); time.sleep(.6); s.home()
def use(s,name,at,sc=1,an=0):
    s.home(); s.keys('su'); time.sleep(.6); s.key('s'); s.type(f'{sc}\n'); time.sleep(.2); s.key('a'); s.type(f'{an}\n'); time.sleep(.2)
    if name: s.pick(name,(60,60,160,240)); time.sleep(.3); s.key('o') if s.window() else None
    else: s.click(248,122)
    time.sleep(.5); s.xy(at); time.sleep(.5); s.home()
def sq(s): parts(s); make(s,'SQ','20,20')
def s1(s): sq(s); use(s,None,'100,100')
def s2(s): sq(s); use(s,None,'100,100',1,45)
def s3(s): sq(s); use(s,None,'100,100',2.5)
def s4(s): s1(s); sel(s,'es','95,95','105,105'); s.key('x'); s.type('3\n'); s.key('y'); s.type('1.5\n'); time.sleep(.2); s.key('o'); time.sleep(.4); s.xy('100,100'); time.sleep(.5); s.home()
def s5(s): s1(s); sel(s,'ei','95,95','105,105'); s.xy('150,20','150,160'); time.sleep(.6); shot('s5a'); s.key('f'); time.sleep(.2); s.key('o'); time.sleep(.5); s.home()
def s6(s): s1(s); line(s,'100,120','130,120'); make(s,'OUTER','100,100','90,90','140,130'); use(s,'OUTER','180,60')
def s7(s): s1(s); sel(s,'ae','95,95','105,105'); s.key('y') if s.window() else None; time.sleep(.6); shot('sexp'); s.home()
def s8(s): sq(s); s.layer(3); use(s,None,'100,100'); s.layer(1)
def s9(s): s1(s); sel(s,'ee','95,95','105,105'); time.sleep(.5); shot('s9a'); s.key('y'); time.sleep(.8); shot('s9b'); s.home(); shot('s9c')
def many(s):
    line(s,'10,10','18,16'); sel(s,'ea'); s.key('l'); s.key('t'); s.type('19\n'); time.sleep(.3); s.key('o'); time.sleep(.4); s.xy('10,10','22,10'); time.sleep(1); s.home()
    sel(s,'ea'); s.key('l'); s.key('t'); s.type('15\n'); time.sleep(.3); s.key('o'); time.sleep(.4); s.xy('10,10','10,20'); time.sleep(12); s.home()
D=[('K01','corner-two-lines',ell,None),
 ('K02','corner-fillet-r20',lambda s:corner(s,'f',[('r',20)]),None),
 ('K03','corner-chamfer-20x10',lambda s:corner(s,'c',[('a',20),('b',10)]),None),
 ('K04','cross-two-lines',cross_,None),
 ('K05','cross-trimmed',trim,None),
 ('K06','cross-broken',brk,None),
 ('K07','line-single-40-160',one,None),
 ('K08','line-offset-10',off,None),
 ('K09','circle-offset-10',coff,None),
 ('K10','circle-broken',cbrk,None),
 ('K11','extend-before',ext0,None),
 ('K12','extend-after',ext,None),
 ('K13','four-lines',four,None),
 ('K14','four-lines-joined',join,None),
 ('K15','polyline-doubled',dbl,None),
 ('K16','tween-two-lines',tween,None),
 ('S00','symbol-parts-loose',parts,None),
 ('S01','symbol-placed',s1,None),
 ('S02','symbol-placed-45deg',s2,None),
 ('S03','symbol-placed-scale-2.5',s3,None),
 ('S04','symbol-use-scaled-3x1.5',s4,None),
 ('S05','symbol-use-mirror-flipped',s5,None),
 ('S06','symbol-nested',s6,None),
 ('S07','symbol-exploded',s7,None),
 ('S08','symbol-on-layer-3',s8,None),
 ('S09','symbol-use-erased',s9,None),
 ('X01','many-320-lines',many,None)]
def pickmode(s):
    s.still()
    if not s.lit('Pk'): s.key('F4'); time.sleep(.3)
def brk(s): cross_(s); s.home(); s.keys('eb'); time.sleep(.5); pickmode(s); s.xy('130,80'); time.sleep(.6); shot('br1'); s.xy('60,80'); time.sleep(.6); shot('br2'); s.xy('80,80'); time.sleep(.8); s.home()
def cbrk(s): circ(s); s.home(); s.keys('eb'); time.sleep(.5); pickmode(s); s.xy('50,80'); time.sleep(.6); shot('br3'); s.xy('110,80'); time.sleep(.6); shot('br4'); s.xy('80,110'); time.sleep(.8); s.home()
D=[(a,b,{'K06':brk,'K10':cbrk}.get(a,c),e) for a,b,c,e in D]
