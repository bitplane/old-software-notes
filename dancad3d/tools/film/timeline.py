"""timeline.py - which moment of which recording is on the screen when, how close, and where each sentence starts. Writes timeline.json"""
import json,sys
GAP,LINE=.25,.4; V=json.load(open('voice/list.json')); EV={}
def e(r,k,n=0):
    """the time in recording r when key k was pressed for the n-th time"""
    if r not in EV: EV[r]=json.load(open(f'rec/{r}.json'))
    return [t for t,q in EV[r] if q==k][n]
F=(0,0,1,1); P=(.05,.08,.9,.9); T=(0,.25,1,.61)      # whole screen, coloured picture, text without head and bottom line
D,I,X,R,M='Delete','Insert','Escape','Return','KP_Multiply'
# line: [(sentence, seconds after its start, recording, from, to, view)]; plays from..to until the next entry, never slower than it was, then stands still
def span(r,a,b,o,v=F,s=0): return (s,o,r,a,b,v)
A=dict(
a1=[(0,0,'t8b',2,2,P),(2,0,'t8b',2,2,(.24,.12,.62,.62))],
a2=[(0,0,'t8b',2,2.1,P),(0,1.2,'t8b',e('t8b','KP_Add')-.2,None,P)],
b1=[(0,0,'t1',e('t1','>b1'),e('t1','>b1')+3.3,F),(1,0,'t1',e('t1',M)-1,e('t1',M)+1.3,F),(2,0,'t1',e('t1',M)+1.3,e('t1',M)+1.3,F)],
b2=[(0,0,'t1',e('t1','>x')-.2,e('t1','>x')-.2,(0,0,.66,.66)),(1,0,'t1',e('t1','>x')-.1,e('t1','>z')-.05,(0,0,.66,.66)),(1,1.35,'t1',e('t1','>z')-.05,e('t1','>y')-.05,(0,0,.66,.66)),(2,0,'t1',e('t1','>y')-.05,e('t1','>y')+3.2,(0,0,.66,.66))],
b3=[(0,0,'t1',e('t1','>b3'),e('t1','>b3')+.8,F),(1,0,'t1',e('t1','>b3')+.8,e('t1',I,0)+.8,F),(2,0,'t1',e('t1',I,1)-.3,e('t1',I,1)+.7,F),(2,1.2,'t1',e('t1',I,2)-.3,e('t1',I,2)+.7,F),(2,2.4,'t1',e('t1',I,3)-.3,e('t1',I,3)+.7,F),(3,0,'t1',e('t1',I,4)-.4,e('t1',I,4)+2.4,F)],
c1=[(0,0,'t2',e('t2','>c1'),e('t2','n')+.7,F),(1,0,'t2',e('t2','n')+.7,e('t2',R)-.1,F),(2,0,'t2',e('t2',R)-.1,e('t2','>c2')-.2,F)],
c2=[(0,0,'t2',e('t2','>c2'),e('t2',R,6)-.1,F),(1,0,'t2',e('t2',R,6)-.1,e('t2',X,1)+.5,F)],
c3=[(0,0,'t2',e('t2',R,7),e('t2',X,2)+.5,F),(1,0,'t2',e('t2','>c3')-1.3,e('t2','>c3')+.9,F),(2,0,'t2',e('t2',X,3)-.7,e('t2',X,3)+2,F)],
c4=[(0,0,'t2',e('t2','>c4'),e('t2','n',1)+.1,F),(1,0,'t2',e('t2','n',1)+.2,e('t2',X,4)+1.4,F)],
d1=[(0,0,'t3',e('t3','>d1'),e('t3',R)-.1,F),(1,0,'t3',e('t3',X)-2.2,e('t3',X)+1.5,F)],
d2=[(0,0,'t3',e('t3','>d2'),e('t3',I,0)+.8,F),(0,5.2,'t3',e('t3',I,1)-.3,e('t3',I,1)+.7,F),(0,6.35,'t3',e('t3',I,2)-.3,e('t3',I,2)+.7,F),(0,7.5,'t3',e('t3',I,3)-.3,e('t3',I,3)+.7,F),(1,0,'t3',e('t3',I,4)-.3,e('t3',I,4)+.7,F),(1,1.1,'t3',e('t3',I,5)-.3,e('t3',I,5)+.7,F),(1,2.2,'t3',e('t3',I,6)-.3,e('t3',I,6)+.7,F),(1,3.3,'t3',e('t3',I,7)-.3,e('t3',I,7)+2.5,F)],
d3=[(0,0,'t4',e('t4',D,0)-.3,e('t4',I,0)+.7,F),(0,3.1,'t4',e('t4',I,1)-.3,e('t4',I,1)+.6,F),(0,4.1,'t4',e('t4',I,2)-.3,e('t4',I,2)+.6,F),(0,5.1,'t4',e('t4',X,2)-.4,e('t4',X,2)+1.4,F)],
e1=[(0,0,'t4',e('t4','>e1')-.4,e('t4','t')+.2,F),(1,0,'t4',e('t4','t')+.2,e('t4','t')+2,F),(2,0,'t4',e('t4','i')-.7,e('t4','i')+3,F)],
e2=[(0,0,'t4',e('t4','>e2'),e('t4','>e2')+2.2,F),(1,0,'t4',e('t4','>end')-2,e('t4','>end')-1,F)],
f1=[(0,0,'t5',e('t5','>f1'),e('t5','c')+.5,F),(1,0,'t5',e('t5','c')+.5,e('t5',R)-.3,F),(2,0,'t5',e('t5',R)-.3,e('t5',R)+2,F),(2,1.9,'t5',e('t5',R)+3,e('t5',R)+3,(.36,.37,.3,.3))],
f2=[(0,0,'t5',e('t5','c',1)+.5,e('t5',R,1)+1.6,F),(1,0,'t5',e('t5',R,1)+3,e('t5',R,1)+3,(.39,.32,.4,.4))],
f3=[(0,0,'t5',e('t5','>f3')-.5,e('t5','>f3')-.5,F),(1,0,'t5',e('t5',R,2)-.2,e('t5',X,0)+1.5,F),(2,0,'t5',e('t5',X,0)+3,e('t5',X,0)+3,F),(2,1.0,'t5',e('t5',X,0)+3,e('t5',X,0)+3,(.36,.27,.43,.43))],
g1=[(0,0,'t6',e('t6',X)-.4,e('t6',X)+1.2,F),(0,1.45,'t6',e('t6',R,1)-.3,e('t6',R,1)+1.2,F),(1,0,'t6',e('t6',R,1)+1.2,e('t6',R,1)+3,F),(1,1.0,'t6',e('t6',R,1)+3,e('t6',R,1)+3,(.2,.18,.4,.4))],
g2=[(0,0,'t6','%',e('t6',R,2)-.2,F),(1,0,'t6',e('t6',R,2)-.2,e('t6',R,2)+3,F),(2,0,'t6',e('t6',R,2)+4,e('t6',R,2)+4,(.03,.26,.46,.46))],
g3=[(0,0,'t6',e('t6',R,2)+4,e('t6',R,2)+4,F),(0,2.3,'t6b',e('t6b',I,0)-1.0,e('t6b',I,0)+.8,F),(1,0,'t6b',e('t6b',I,1)-.5,e('t6b',I,1)+.8,F),(1,1.2,'t6b',e('t6b','>end')-1,e('t6b','>end')-1,(.2,.1,.5,.5))],
h1=[(0,0,'t7',e('t7','>h1')-.3,e('t7','>h1')+1.4,F),(1,0,'t7',e('t7',R,1)-.8,e('t7',X,1)+.5,F),(2,0,'t7',e('t7','>end')-6,e('t7','>end')-1,F)],
h2=[(0,0,'t7',e('t7','>end')-1,e('t7','>end')-1,(.13,.1,.5,.5)),(1,0,'t7',e('t7','>end')-1,e('t7','>end')-1,F)],
i1=[(0,0,'t8',e('t8',R)+.5,e('t8',R)+1.4,T),(1,0,'t8',e('t8','n')+.2,e('t8',R,1)-.3,T)],
i2=[(0,0,'t8',e('t8','KP_Add')-1.5,e('t8','KP_Add',4)-.1,P),(0,4.3,'t8',e('t8','KP_Subtract',8)-.1,e('t8','KP_Subtract',11)+1,P)],
j1=[(0,0,'t9',e('t9','>j1b'),e('t9',X)+.2,F),(1,0,'t9',e('t9',X)+.2,e('t9',X)+5,F)],
j2=[(0,0,'t10',e('t10','a')+1.5,e('t10','a')+3,F),(1,0,'t10',e('t10','a')+3,e('t10','a')+8.5,F),(1,1.9,'t10',e('t10','F1')-.4,e('t10','F1')-.4,(0,.05,.62,.62))],
j3=[(0,0,'t11','PLAY',None,P),(1,0,'t11',e('t11','b')-.3,None,P)],
j4=[],
k1=[(0,0,'t13',e('t13','=DRIVERS\\DXF.PLT')+.2,e('t13','=DRIVERS\\DXF.PLT')+3.9,T),(1,0,'t13',e('t13','n')+2,e('t13',R,1)-.2,T),(2,0,'t13',e('t13','space')-.2,e('t13','space')-.2,F),(3,0,'t13',e('t13','space')-.2,e('t13','space')-.2,(.17,.25,.5,.5))],
k2=[(0,0,'t12',e('t12','c')+1.5,e('t12','c')+1.6,P),(0,4.2,'t12',e('t12','KP_Add')-.2,None,P)])
EX={'d2.0':3.4,'d2.1':2.2,'d3.0':3.2,'e1.1':.8,'f1.2':3.2,'g3.1':1.0,'i2.0':2.4,'j2.2':1.0,'j2.4':1.5,'j3.1':2,'k2.1':3.3}
PLAY=json.load(open('work/play.json'))
voice=[]; items=[]; where={}; t=1.0
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(x,n) in enumerate(V[l]): S.append(t); voice.append((f'{l}.{k}',0,n,t)); t+=n+GAP+EX.get(f'{l}.{k}',0)
    for k,o,rec,a,b,v in A[l]: items.append([l,max(0,S[k]+o) if items else 0,rec,PLAY if a=='PLAY' else a,b,v])
    t+=LINE-GAP
run=t; pic=[]
for i,(l,s,rec,a,b,v) in enumerate(items):
    z=items[i+1][1] if i+1<len(items) else run
    if a=='%': a=b-(z-s)*1.3
    if b is None: b=a+z-s
    r=max(1,(b-a)/(z-s)) if b>a else 1; m=min(z,s+(b-a)/r); pic.append((rec,a,a+(m-s)*r,s,m,v))
    if z-m>.001: pic.append((rec,a+(m-s)*r,a+(m-s)*r,m,z,v))
    if r>2.3: print('fast',l,round(r,2))
    if z-m>5: print('still',l,round(z-m,1))
pic.append(('*card',0,0,run,run+4,F)); T_=run+4
print('length %d:%04.1f'%divmod(T_,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T_,pic=pic,voice=voice,where=where),open('timeline.json','w'))
