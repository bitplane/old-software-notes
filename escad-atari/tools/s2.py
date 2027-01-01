import runpy,os
g=runpy.run_path(os.environ['ESCAD_WORK']+'/s1.py'); P,xy,line,chain,circ,D0=(g[k] for k in ('P','xy','line','chain','circ','D'))
def at(x,y): do(f'c:{round(317+6*x)},{round(176+6*y)}','w:1.2')
def nopic():
    for i in range(6): do('c:600,380,3','w:0.3')
def pick(cmdname,*pts,ans=None,w=3):
    nopic()
    for p in pts: at(*p)
    cmd(cmdname,w)
    if ans is not None:
        for i,a in enumerate(ans):
            do('k:Escape','t:'+a)
            if i+1<len(ans): do('k:Tab')
        do('k:Return','w:3')
def X(*steps):
    def f():
        for s in steps: pick(*s[0],**s[1])
    return f
def S(*a,**k): return (a,k)
def typed(t):
    def f(): do('t:'+t,'k:Return','w:6')
    return f
D={}
def add(n,*l,**k): D[n]=dict(b=P+[a for i in l for a in (i if isinstance(i,list) else [i])],**k)
base=line(0,0,40,30)
two=base+line(0,30,40,0)
square=chain((0,0),(20,0),(20,20),(0,20),(0,0))
ring=circ(20,15,10)
add('POINT',xy(10,5),'POIN')
add('POINTS',xy(0,0),xy(10,5),xy(-20,15.5),'POIN')
add('CIRC20',circ(20,15,20))
add('CIRCNEG',circ(-20,-15,10))
# arcs: BRAK the circle at its top
brk=S('brak',(20,10))
add('ARCS',ring,x=X(brk))
add('ARC90',ring,x=X(brk,S('dele-pic',(23.54,11.46+0))))
D['ARC270']=D.pop('ARC90')
add('ARC90',ring,x=X(brk,S('dele-pic',(16.46,18.54))))
keep90=[brk,S('dele-pic',(16.46,18.54))]
add('ARCSWAP',ring,x=X(*keep90,S('swap',(23.54,11.46))))
add('ARCCROSS',ring,x=X(*keep90,S('rota-pic',(20,15),(23.54,11.46),ans=['-45'])))
add('ARCMIRR',ring,x=X(*keep90,S('mirr-pic',(23.54,11.46))))
add('ARCOFFS',ring,x=X(*keep90,S('offs',(23.54,11.46),(30,0),ans=['3'])))
# texts
def text(n,t,x=5,y=5,*pre):
    add(n,*pre,xy(x,y),'TEXT',w=3,x=typed(t))
text('TEXT','ESCAD 123')
text('TEXTBIG','ESCAD 123',5,5,'SETA-SIZE 10')
text('TEXTSM','ESCAD 123',5,5,'SETA-SIZE 0.5')
text('TEXTVER','ESCAD 123',5,5,'TEXT VER')
text('TEXTCOMA','A,B;C "D" 1,5')
text('TEXTPUNC','!$%&/()=?#*+-_<>:.\'')
text('TEXTLONG','THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789 ABCDEFGHIJKLMNOPQRSTUVWXYZ')
text('TEXTNEG','NEGATIVE',-30,-20)
text('TEXTEMPT','',0,0,*base)
add('DIMH',xy(0,0),xy(30,10),xy(30,20),'DIMH')
add('DIMV',xy(0,0),xy(10,15),xy(25,15),'DIMV')
add('DIMNEG',xy(0,0),xy(-12.5,10),xy(-12.5,20),'DIMH')
add('SQUARE',square)
add('FILL',square,x=X(S('fill',(10,10),w=6)))
# edits of one line
mid=(20,15); c0=(-10,-10)
add('MOVED',base,x=X(S('move-pic',mid,ans=['5','3'])))
add('COPYMOVE',base,x=X(S('move-pic-copy',mid,ans=['5','3'])))
add('ROTA90',base,x=X(S('rota-pic',c0,mid,ans=['90'])))
add('ROTA30',base,x=X(S('rota-pic',c0,mid,ans=['30'])))
add('ROTACOPY',base,x=X(S('rota-pic-copy',c0,mid,ans=['90'])))
add('SCAL2',base,x=X(S('scal-pic',c0,mid,ans=['2'])))
add('SCALHALF',base,x=X(S('scal-pic',c0,mid,ans=['0.5'])))
add('MIRRORED',base,x=X(S('mirr-pic',mid)))
add('MIRRCOPY',base,x=X(S('mirr-pic-copy',mid)))
tx=xy(5,5)
for n,st in (('TEXTMOVE',S('move-pic',(5,5),ans=['5','3'])),('TEXTROTA',S('rota-pic',c0,(5,5),ans=['45'])),
             ('TEXTSCAL',S('scal-pic',c0,(5,5),ans=['2'])),('TEXTMIRR',S('mirr-pic',(5,5))),('TEXTEDIT',None)):
    if st: 
        def f(st=st): do('t:ESCAD 123','k:Return','w:7'); pick(*st[0],**st[1])
    else:
        def f(): do('t:ESCAD 123','k:Return','w:7'); pick('chtex',(5,5)); do('k:Escape','t:CHANGED','k:Return','w:3')
    add(n,tx,'TEXT',w=3,x=f)
add('CIRCSCAL',ring,x=X(S('scal-pic',(-10,-10),(20,10),ans=['1.5'])))
# things done to an object
add('TWO',two)
add('ORDER',line(0,30,40,0),base)
add('DELETED',two,x=X(S('dele-pic',(10,7.5))))
add('UNDELETE',two,x=X(S('dele-pic',(10,7.5)),S('undd')))
add('MASKALL',two,'MASK-ALL')
add('MASKPIC',two,x=X(S('mask-pic',(10,7.5))))
add('HOTALL',two,'HOT-PLUS-ALL')
add('HOTPIC',two,x=X(S('hot-plus-pic',(10,7.5))))
add('CHDBCOL',two,'CHDB-ALL-COL-03')
add('CHDBSTY',two,'CHDB-LAS-STY-02')
add('BREAK',base,x=X(S('brak',(20,15))))
add('OFFSLINE',base,x=X(S('offs',mid,(30,0),ans=['4'])))
add('WINK30',xy(0,0),'WINK 30')
add('WINK135',xy(5,5),'WINK 135')
add('HELPHV',xy(0,0),'WINK 180',xy(0,0),'WINK 90')
add('TRIMMED',line(0,0,40,0),line(30,-20,30,20),x=X(S('trim',(10,0),(30,10))))
add('INTSPT',base,line(0,30,40,0),x=X(S('ints',(10,7.5),(10,22.5)),S('poin')) if False else None)
def ints():
    nopic(); at(10,7.5); at(10,22.5); cmd('ints',3); cmd('poin',3)
D['INTSPT']['x']=ints
def tg1():
    nopic(); at(-10,-5); at(20,10); cmd('tg1k',3); cmd('line',3)
add('TANGENT1',ring,x=tg1)
def tg2():
    nopic(); at(0,5); at(30,12); cmd('tg2k',3); cmd('line',3)
add('TANGENT2',circ(0,0,10),circ(30,15,14),x=tg2)
def rd(): do('k:Return','w:3')
add('ROUNDED',line(1.234567,2.345678,45.678912,33.000001),'RDAT',w=4,x=rd)
add('MIXED',line(0,0,40,0),line(40,0,40,30),circ(20,15,10),xy(5,25),'POIN','SETA-SIZE 2.5',xy(5,35),'TEXT',w=4,x=typed('TEST 1'))
for k in list(D):
    if D[k].get('x') is None: D[k].pop('x',None)
for k,v in D0.items(): D.setdefault(k,v)
