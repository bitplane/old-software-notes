"""timeline.py NAME - which moment of the recording is on the screen when, how close, and where each sentence starts. Writes timeline.json"""
import json,sys
R=sys.argv[1]; GAP,LINE=.3,.55; V=json.load(open('voice/list.json')); MK=json.load(open(f'rec/{R}.json')); T0=float(open(f'rec/{R}.t0').read())
def m(n,o=0): return [t for t,q in MK if q==n][0]-T0+o
def key(k,after,n=0):
    """the time of the n-th press of key k after a mark"""
    a=m(after)+T0; return [t for t,q in MK if q=='k:'+k and t>=a][n]-T0
F=(0,0,1,1); TL=(0,0,.5,.5); ST=(.3,.3,.4,.4); SD=(.22,.12,.5,.5); FR=(.28,.2,.42,.42); PL=(.36,.62,.36,.36); DOOR=(.25,.42,.32,.32); MENU=(0,0,.55,.55); N20=(.38,.33,.26,.26); N10=(.41,.37,.28,.28)
def P(n,v=F,o=0): return (m(n+'>')+.3,m(n+'>')+.3,v)      # a still
A=dict(
a1=[(0,0,*P('final')),(1,0,*P('final',DOOR))],
a2=[(0,0,*P('final')),(1,0,*P('g1')),(2,0,*P('final'))],
a3=[(0,0,m('ver')+.3,m('ver')+.3,(.25,0,.5,.5)),(0,3.4,m('empty'),m('empty')+1,F)],
b1=[(0,0,m('empty')+.5,m('b1')+.2,F),(1,0,m('b1')+.3,m('b1sug')+.3,MENU),(2,0,m('b1sug')+.3,m('b1sug')+1,MENU)],
b2=[(0,0,m('b1sug')+1,m('b1sug')+1,(0,0,.4,.4)),(1,0,m('b1sug')+1,m('b1sug')+1,(0,0,.4,.4)),(2,0,m('b2type'),m('b2copy')+.6,(0,0,.4,.4))],
c1=[(0,0,m('c1')+.2,key('1','c1')-1.6,TL),(1,0,key('1','c1')-.7,key('0','c1')+.15,TL)],
c2=[(0,0,m('c2')+1.0,key('Return','c2',0)-.6,TL),(1,0,key('Return','c2',0)-.6,key('Return','c2',2)+.1,TL),(1,2.4,m('c2flat')-.3,m('c2flat')+.2,F),(2,0,m('c2r')+.6,m('c2rot')-.7,TL),(2,2.6,m('c2rot')-.7,m('c2rot')+.2,F)],
c3=[(0,0,*P('c3a')),(1,0,m('c3th')+.3,m('c3done')+.2,F),(2,0,*P('c3b'))],
d1=[(0,0,m('d1')+.2,m('d1v')+.2,F),(1,0,key('Return','d1line',5)-.4,key('Return','d1line',8)+.3,FR),(1,1.3,key('Return','d1line',15)-.6,key('Return','d1line',17)+.3,FR),(1,2.3,key('Return','d1line',28)-.4,key('Return','d1line',29)+.3,FR),(2,1.0,m('d1end')-1.0,m('d1end')+.8,FR)],
d2=[(0,0,m('d1end')+.8,m('d1end')+1.2,FR),(1,0,m('d2')+.1,m('d2end')+.2,F),(1,2.9,*P('d2'))],
d3=[(0,0,m('d3')+.4,m('d3end')+.1,F),(0,1.7,*P('d3'))],
d3b=[(0,0,m('d3b')+.2,m('d3b')+2.6,MENU),(1,0,m('d3b')+2.6,m('d3b')+2.6,MENU)],
d4=[(0,0,key('Return','d4',12)-.6,m('d4in')-.3,PL),(0,2.0,m('d4last')-2.4,m('d4last')-.1,PL),(1,0,m('d4last')+.6,m('d4th')+.1,PL),(2,0,m('d4th')+.3,m('d4thend')+.2,F),(2,1.8,*P('d4')),(3,0,*P('d4',(.28,.2,.38,.38))),(4,0,*P('d4',(.28,.2,.38,.38)))],
e1=[(0,0,m('e1v')-1.6,m('e1v')+.3,F),(1,0,m('e1arc')+.5,m('e1arc')+7,F),(2,0,m('e1end')-1.2,m('e1end')+.2,SD),(2,1.4,*P('e1',SD))],
e2=[(0,0,m('e2')+.4,m('e2end')+.1,F),(1,0,*P('e2',SD)),(2,0,*P('e2',SD))],
e3=[(0,0,*P('e2',SD)),(1,0,m('e3')+.4,m('e3end')+.1,F),(1,3.3,*P('e3')),(2,0,*P('e3'))],
e4=[(0,0,m('e4cut')-.6,m('e4cut')+.2,F),(0,.9,*P('e4',(.2,.12,.6,.6))),(1,0,m('e4lay')+.3,m('e4turn')+.1,F),(1,1.9,m('e4turned')-1,m('e4turned')+.1,F)],
f1=[(0,0,*P('f1')),(1,0,m('f1q')+.1,m('f2ask')-.1,F)],
f2=[(0,0,m('f2ask')+.8,m('f2ask')+1,(0,0,.6,.6)),(1,0,m('f2c')-.4,m('f2cend')+.2,F),(1,2.0,*P('f2c',DOOR)),(2,0,m('f2tend')-.8,m('f2tend')+.2,F),(2,1.4,*P('f2t'))],
g1=[(0,0,*P('f2t',DOOR)),(1,0,key('Return','g1')-1.5,key('Return','g1')+.3,MENU),(1,2.5,m('g1v')-.6,m('g1v')+.3,F),(2,0,*P('g1',(.2,.12,.6,.6)))],
g2=[(0,0,m('g2')+.3,m('g2end')-.2,F),(1,0,*P('g2',N20))],
g3=[(0,0,*P('g2',N20)),(1,0,*P('g2',N20))],
g4=[(0,0,m('g4')+.3,m('g4')+2.2,F),(0,1.4,m('g4end')-1.4,m('g4end')+.1,F),(1,0,*P('g4',N10))],
h1=[(0,0,*P('g4')),(1,0,key('Return','h1')-1.5,key('Return','h1')+.3,MENU),(1,2.5,*P('h1'))],
h2=[(0,0,m('h2')+.2,m('h2box')+.4,F),(1,0,m('h2boxed')-1.6,m('h2boxed')+.3,ST),(2,0,m('h2boxed')+.6,m('h2moved')+.2,ST),(2,2.7,*P('h2',ST))],
h3=[(0,0,*P('h2',N10)),(1,0,*P('h2',N10)),(2,0,m('h3')+.4,m('h3del')-.3,ST),(2,1.2,m('h3end')-1.2,m('h3end')+.1,ST)],
h4=[(0,0,*P('h3',N10)),(1,0,*P('h3',N10))],
i1=[(0,0,*P('final')),(0,1.3,m('i1')+.4,m('i1')+4.5,F),(1,0,m('i1plan')-.4,m('i1plan')+.3,F),(1,.8,m('i1front')-.6,m('i1front')+.3,F),(1,1.8,m('i1side')-.6,m('i1side')+.3,F),(2,0,m('i1persp')-1.5,m('i1persp')+.1,F),(2,1.8,*P('i1',(0,.5,.5,.5)))],
i2=[(0,0,*P('i1')),(1,0,m('i2end')-.6,m('i2end')+.2,F),(1,1.0,*P('i2'))],
j1=[(0,0,m('j1ask')-1.3,m('j1ask')+1.4,F),(0,2.7,m('j1dir')-1,m('j1dir')-.2,F),(1,0,m('j1load')+.1,m('j1loaded')+.1,F),(1,2.0,*P('j1'))],
j2=[(0,0,*P('g2',N20)),(0,2.6,*P('h3',N10)),(1,0,*P('final'))])
EX={'j1.0':1.6,'f2.2':1.6,'h4.1':.8,'i2.1':.8,'j2.1':2.4,'g2.1':.4,'d4.4':.3}
CALM=[(47,49.3),(67,69.3),(84,92.2),(109.7,112.5),(121,126),(128.2,133),(139.5,144.2),(160,162),(166,169.3),(183.8,188),(198.2,200.2),(256.8,258.6)]
NOTE={'g3':(0,1,'63% of 20\n= 12.6 in'),'g4':(1,1,'10 of 20\n= 50%'),'h4':(1,1,'13 of 20\n= 65%')}
voice=[]; items=[]; where={}; notes=[]; t=.8
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(x,n) in enumerate(V[l]): S.append(t); voice.append((f'{l}.{k}',0,n,t)); t+=n+GAP+EX.get(f'{l}.{k}',0)
    if l in NOTE: a,b,x=NOTE[l]; notes.append((S[a],S[b]+V[l][b][1]+.2,x))
    for k,o,a,b,v in A[l]: items.append([l,max(0,S[k]+o) if items else 0,a,b,v])
    t+=LINE-GAP
run=t; pic=[]
for i,(l,s,a,b,v) in enumerate(items):
    z=items[i+1][1] if i+1<len(items) else run
    assert z>s,(l,s,z)
    r=max(1,(b-a)/(z-s)) if b>a else 1; e=min(z,s+(b-a)/r) if b>a else s
    if e>s: pic.append((R,a,a+(e-s)*r,s,e,v))
    if z-e>.001: pic.append((R,a+(e-s)*r,a+(e-s)*r,e,z,v))
    if r>2.3: print('fast',l,round(r,2))
    if z-e>6: print('still',l,round(z-e,1))
pic.append(('*card',0,0,run,run+4,F)); T_=run+4
print('length %d:%04.1f'%divmod(T_,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T_,pic=pic,voice=voice,where=where,notes=notes,calm=CALM),open('timeline.json','w'))
