import runpy,os
g=runpy.run_path(os.environ['ESCAD_WORK']+'/s2.py',init_globals=dict(do=do,cmd=cmd))
G=g; D=g['D']; P,xy,line,chain,circ,add,S,X,pick,at,nopic,base,two,ring,brk,text,typed=(g[k] for k in 'P xy line chain circ add S X pick at nopic base two ring brk text typed'.split())
g['do']=do; g['cmd']=cmd
three=two+line(-30,-20,-30,20)
add('THREE',three)
add('DELETED',three,x=X(S('dele-pic',(10,7.5))))
add('UNDELETE',three,x=X(S('dele-pic',(10,7.5)),S('undd')))
rp=ring+[xy(20,15),'POIN']
ka=[brk,S('dele-pic',(16.46,18.54))]
add('ARCS',rp,x=X(brk))
add('ARC90',rp,x=X(*ka))
add('ARC270',rp,x=X(brk,S('dele-pic',(23.54,11.46))))
add('ARCSWAP',rp,x=X(*ka,S('swap',(23.54,11.46))))
add('ARCCROSS',rp,x=X(*ka,S('rota-pic',(20,15),(23.54,11.46),ans=['-45'])))
add('ARCMIRR',rp,x=X(*ka,S('mirr-pic',(23.54,11.46))))
add('ARCOFFS',rp,x=X(*ka,S('offs',(23.54,11.46),(30,0),ans=['3'])))
add('ARCPT',rp)
add('CROSS',line(0,0,40,0),line(30,-20,30,20))
for n in ('MASKALL','MASKPIC','HOTALL','HOTPIC','CHDBCOL','CHDBSTY','MASKALL'): D[n]['fresh']=True
def lst(*clicks):
    def f():
        for c in clicks: do(c,'w:4')
    return f
def mirr(*pts,pre=None,item='c:320,170'):
    def f():
        if pre: pre()
        nopic()
        for p in pts: at(*p)
        cmd('mirr-pic',3); do(item,'w:5')
    return f
mid=(20,15)
D['MIRRORED']['x']=mirr(mid)
D['MIRRCOPY']=dict(D['MIRRORED'],x=mirr(mid,item='c:320,214'))
def typedt(): do('t:ESCAD 123','k:Return','w:7')
D['TEXTMIRR']['x']=mirr((5,5),pre=typedt)
def trot(deg):
    def f():
        typedt(); pick('rota-pic',(-10,-10),(5,5),ans=[deg])
    return f
D['TEXTROTA']['x']=trot('90')
def am():
    for s in ka: pick(*s[0],**s[1])
    nopic(); at(23.54,11.46); cmd('mirr-pic',3); do('c:320,170','w:5')
D['ARCMIRR']['x']=am
add('COLRED',['SETA-LINECO 03'],base)
add('CHDBCOL',two,'CHDB-ALL-COL 03')
add('CHDBSTY',two,'CHDB-LAS-STY 02')
for n in ('CHDBCOL','CHDBSTY'): D[n]['fresh']=True
D['COLRED']=dict(b=P+['SETA-LINECO-03']+base,x=lst('c:296,123'),w=8)
D['CHDBCOL']=dict(b=P+two+['CHDB-ALL-COL 03'],x=lst('c:296,123'),w=9,fresh=True)
def nop3():
    for i in range(3): do('c:600,380,3','w:0.5')
def mir(cmdn,el,pre=None):
    def f():
        if pre: pre()
        nop3(); at(30,-20); at(*el); cmd(cmdn,6)
    return f
D['MIRRORED']=dict(b=P+base,x=mir('mirr-pic',(20,15)))
D['MIRRCOPY']=dict(b=P+base,x=mir('mirr-pic-copy',(20,15)))
D['TEXTMIRR']=dict(b=P+[xy(5,5),'TEXT'],w=3,x=mir('mirr-pic',(5,5),typedt))
def am2():
    for s in ka: pick(*s[0],**s[1])
    nop3(); at(0,-20); at(23.54,11.46); cmd('mirr-pic',6)
D['ARCMIRR']=dict(b=P+rp,x=am2)
def rd2():
    pick('rota-pic',(-10,-10),(20,15),ans=['30']); cmd('rdat',4); do('k:Return','w:4')
D['ROUNDED']=dict(b=P+base,x=rd2)
D['CHDBSTY']=dict(b=P+two,x=lambda:cmd('CHDB LAS STY 02',6))
def tg2():
    nop3(); at(0,5); at(30,22); cmd('tg2k',4); cmd('line',4)
D['TANGENT2']['x']=tg2
for n in 'CIRCSCAL MIRRORED MIRRCOPY TEXTMIRR TEXTROTA ARCMIRR ROUNDED CHDBSTY TANGENT2 ARCOFFS'.split(): D[n]['fresh']=True
D['CHDBSTY']=dict(b=P+two,x=lambda:pick('CHDB-PIC-STY 02',(10,7.5)))
D['TEXTR45']=dict(b=P+[xy(5,5),'TEXT'],w=3,x=trot('45'),fresh=True)
D['CHDBSTY']['fresh']=True
D['TEXTVER']=dict(b=P+[xy(5,5),'TEXT VER'],w=3,x=typedt)
D['COLRED']=dict(b=P+base+['CHDB-ALL-COL 03'],x=lst('c:296,123'),w=9,fresh=True)
