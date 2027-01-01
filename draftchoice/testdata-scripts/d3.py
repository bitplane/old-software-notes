# batch 3: text, dimensions, sheets and settings
def ts(s,h=8,w=6,a=0,sp=1,al='l'): s.text_setup(h,w,a,sp,al,'1')
def t(s,h=8,w=6,a=0,sp=1,al='l',lines=('DraftChoice',),at=(80,100)): ts(s,h,w,a,sp,al); s.say(at[0],at[1],*lines)
def fit(s): ts(s,al='f'); s.home(); s.keys('dtp'); s.xy('40,100','160,100'); time.sleep(.3); s.type('DraftChoice\n'); time.sleep(.3); s.home()
def altcode(s,n):
    s.raw('Alt_L',1); time.sleep(.1)
    for c in str(n): s.raw('KP_'+c,1); time.sleep(.05); s.raw('KP_'+c,0); time.sleep(.08)
    s.raw('Alt_L',0); time.sleep(.2)
def accents(s):
    ts(s); s.home(); s.keys('dtp'); s.xy('80,100'); time.sleep(.3)
    s.type('A ')
    for n in (130,32,129,32,164,32,135,32,248,32,241,32,156,32):
        if n==32: s.type(' ')
        else: altcode(s,n)
    s.type('Z\n'); time.sleep(.3); s.home()
def rot(s): t(s); sel(s,'er'); s.key('a'); s.type('30\n'); time.sleep(.2); s.key('o'); time.sleep(.4); s.xy('80,100'); time.sleep(.5); s.home()
def flip(s): t(s); sel(s,'ei'); s.xy('130,20','130,150'); time.sleep(.4); s.key('f'); s.key('o'); time.sleep(.5); s.home()
def units(s,k=None,fix=None):
    s.home(); s.keys('ou'); time.sleep(.3)
    if k: s.key(k); time.sleep(.15)
    if fix is not None: s.key('x'); time.sleep(.15); s.type(f'{fix}\n'); time.sleep(.15)
    s.key('o'); time.sleep(.3); s.home()
def dim(s,h=5,w=4):
    ts(s,h,w); s.dim_setup('n','p'); s.home(); s.keys('mdp'); s.xy('40,100','160,100'); time.sleep(.4); s.home()
def alter(s,k): dim(s); s.home(); s.keys('au'); time.sleep(.3); s.win('2,2','268,188'); time.sleep(.6); s.key(k); time.sleep(.2); s.key('o'); time.sleep(.6); s.home()
def dfix(s): units(s,None,3); dim(s)
def unitsback(s): units(s,'m',2)
def scale100(s): s.new(dwg='100',paper='1'); box(s,'4000,4000','12000,10000')
def metres(s): s.new(unit='e',dwg='1',paper='10'); box(s,'4,4','12,10')
def inches(s): s.new(unit='i',dwg='1',paper='25.4'); box(s,'1,1','5,3')
def unused(s):
    s.home(); s.keys('fnu'); s.key('i'); time.sleep(.2); s.key('x'); time.sleep(.2); s.type('2\n'); s.key('o'); time.sleep(.5); s.key('m'); time.sleep(.2); s.key('s'); time.sleep(.2); s.key('a'); time.sleep(.2)
    s.key('w'); time.sleep(.2); s.type('1\n'); s.key('p'); time.sleep(.2); s.type('1\n'); s.key('o'); time.sleep(.8); shot('inchsheet'); box(s,'1,1','5,3')
def nosheet(s): s.new(size='e'); box(s,'40,40','120,100'); s.keys('ia'); time.sleep(.8); s.home()
def size(s,k): s.new(size=k); box(s,'40,40','120,100')
def view(s):
    box(s,'40,40','120,100'); s.home(); s.keys('is'); time.sleep(.5); s.choose('View-2',(0,60,640,330),(400,(100,300))) if False else None; s.pick('View-2'); time.sleep(.4); shot('view_w'); s.key('o'); time.sleep(.5); s.xy('30,30','130,110'); time.sleep(.5); s.home()
def zoomed(s): box(s,'40,40','120,100'); s.home(); s.keys('iw'); time.sleep(.3); s.xy('30,30','130,110'); time.sleep(.8); s.home()
def refs(s,k):
    s.home(); s.keys('or'); time.sleep(.3); s.key(k); time.sleep(.2); s.key('o'); time.sleep(.3); s.home(); line(s,'40,100','160,130')
def refsback(s): s.home(); s.keys('or'); time.sleep(.3); s.key('1'); s.key('o'); time.sleep(.3); s.home()
def grid(s,vals):
    s.home(); s.keys('og'); time.sleep(.3)
    for key,v in zip('xyhv',vals): s.key(key); time.sleep(.15); s.type(f'{v}\n'); time.sleep(.15)
    s.key('g'); time.sleep(.15); s.key('s'); time.sleep(.15); s.key('o'); time.sleep(.5); s.home()
def gridsnap(s): box(s,'40,40','120,100'); grid(s,(10,10,5,5))
def gridoff(s):
    s.home(); s.keys('og'); time.sleep(.3); s.key('g'); s.key('s'); s.key('o'); time.sleep(.5); s.home()
D=[('T01','text-base',t,None),
 ('T02','text-16x12',lambda s:t(s,16,12),None),
 ('T03','text-width-12',lambda s:t(s,8,12),None),
 ('T04','text-angle-45',lambda s:t(s,a=45),None),
 ('T05','text-centre',lambda s:t(s,al='c'),None),
 ('T06','text-right',lambda s:t(s,al='r'),None),
 ('T07','text-fitted',fit,None),
 ('T08','text-three-lines',lambda s:t(s,lines=('One','Two','Three'),at=(40,140)),None),
 ('T09','text-three-lines-space-2',lambda s:t(s,sp=2,lines=('One','Two','Three'),at=(40,140)),None),
 ('T10','text-long',lambda s:t(s,4,3,lines=('The quick brown fox jumps over the lazy dog. '*3,),at=(5,100)),None),
 ('T11','text-accents',accents,None),
 ('T12','text-empty',lambda s:t(s,lines=('',)),None),
 ('T13','text-rotated-by-edit-30',rot,None),
 ('T14','text-mirror-flipped',flip,None),
 ('M01','dim-base',dim,None),
 ('M02','dim-altered-to-inch',lambda s:alter(s,'i'),None),
 ('M03','dim-fix-3',dfix,unitsback),
 ('M04','dim-altered-to-feet',lambda s:alter(s,'t'),None),
 ('M05','dim-altered-to-no-unit',lambda s:alter(s,'n'),None),
 ('M06','dim-text-10x8',lambda s:dim(s,10,8),None),
 ('U01','sheet-scale-1to100',scale100,None),
 ('U02','sheet-unit-metre',metres,None),
 ('U03','sheet-unit-inch',inches,None),
 ('U04','sheet-size-b',lambda s:size(s,'b'),None),
 ('U05','sheet-size-d',lambda s:size(s,'d'),None),
 ('U06','sheet-size-none',nosheet,None),
 ('U07','view-2-set',view,None),
 ('U08','saved-zoomed-in',zoomed,None),
 ('U09','ref-mark-plus',lambda s:refs(s,'3'),refsback),
 ('U10','grid-and-snap-on',gridsnap,gridoff)]
def view(s):
    box(s,'40,40','120,100'); s.home(); s.keys('is'); time.sleep(.6); s.pick('View-2'); time.sleep(.6); shot('v1'); s.type('DETAIL\n'); time.sleep(.8); shot('v2'); s.xy('30,30'); time.sleep(.5); shot('v3'); s.xy('130,110'); time.sleep(.8); shot('v4'); s.home()
D=[(a,b,view if a=='U07' else c,e) for a,b,c,e in D]
