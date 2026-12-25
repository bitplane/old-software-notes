"""timeline.py - which moment of the two recordings is on the screen when, how close, and where each sentence starts. Writes timeline.json"""
import json
GAP,LINE=.28,.5; V=json.load(open('voice/list.json')); MK={}
for k in 'ab':
    t0=float(open(f'rec/{k}.t0').read()); MK[k]=[(float(l.split()[0])-t0,l.split()[1]) for l in open(f'rec/marks-{k}.txt')]
def m(k,n): return [t for t,q in MK[k] if q==n][0]
F=(0,0,1,1); TL=(0,0,.5,.5); DIA=(.24,.22,.52,.52); RGB=(.33,.27,.38,.38); WORK=(.35,.35,.5,.5); UP=(.2,0,.5,.5); MID=(.27,.24,.5,.5); HAND=(.25,.2,.5,.5); BON=(.2,.2,.5,.5); TICK=(430/1280,621/960,270/1280,202/960)
DIM=(.6,.5,.36,.36); SEAT=(.21,.58,.36,.36); WASH=(.21,.33,.36,.36); CUP=(.21,.17,.36,.36); RIM=(.27,.38,.44,.44); TOP=(.24,.18,.42,.42); LOW=(.15,.2,.55,.55); SIDE=(.6,.22,.4,.5)
def P(k,n,v=F): return (k,m(k,n)+.1,m(k,n)+.1,v)      # a still
def R(k,a,b,v=F): return (k,a,b,v)
A=dict(
a1=[(0,0,*P('b','f-back')),(1,0,*P('a','z-rim')),(2,0,*P('a','z-rim',RIM))],
a2=[(0,0,*P('b','f-back')),(1,0,*P('a','empty',TL)),(2,0,*P('a','empty'))],
b1=[(0,0,*P('a','empty')),(1,0,*R('a',3.5,8.9))],
b2=[(0,0,*R('a',12.0,15.4,DIA)),(0,1.9,*R('a',18.4,20.2,DIA)),(1,0,*R('a',20.2,20.2,DIA))],
b3=[(0,0,*R('a',21.2,21.4,DIA)),(1,0,*R('a',21.5,25.9,DIA)),(2,0,*R('a',28.9,33.6))],
c1=[(0,0,*R('a',34.9,36.4)),(1,0,*R('a',44.8,47.0,UP)),(2,0,*R('a',47.2,53.8,WORK)),(3,0,*R('a',55.4,58.2,WORK)),(3,1.5,*R('a',60.4,63.2,WORK)),(3,2.8,*R('a',65.4,66.4,WORK))],
c2=[(0,0,*R('a',37.7,40.0,DIA)),(1,0,*R('a',40.8,43.2,RGB)),(2,0,*P('a','f-washer',WORK)),(2,1.4,*R('a',84.9,84.9,DIA))],
c3=[(0,0,*R('a',92.2,99.6,WORK)),(0,1.9,*R('a',112.9,113.9,WORK)),(1,0,*R('a',120.4,124.8,WORK)),(2,0,*R('a',125.2,125.2,WORK))],
c4=[(0,0,*R('a',128.4,130.0,WORK)),(1,0,*R('a',130.6,133.9,WORK)),(2,0,*R('a',139.4,144.0,WORK)),(3,0,*P('a','f-cup',WORK))],
d1=[(0,0,*R('a',156.2,164.4,MID)),(1,0,*R('a',169.2,171.9,MID)),(1,1.7,*R('a',180.2,183.6,MID)),(1,3.2,*R('a',186.3,188.6,MID))],
d2=[(0,0,*R('a',212.6,217.0,HAND)),(1,0,*R('a',219.6,223.6,HAND)),(2,0,*R('a',223.8,227.2,HAND)),(2,2.3,*R('a',240.9,248.7,HAND))],
d3=[(0,0,*P('a','f-handle')),(1,0,*R('a',251.8,254.1)),(1,1.4,*R('a',255.6,258.6))],
e1=[(0,0,*R('a',265.6,277.6)),(1,0,*R('a',278.9,283.2))],
e2=[(0,0,*R('a',321.2,325.0)),(1,0,*R('a',325.9,333.4)),(1,1.7,*R('a',344.0,352.7)),(2,0,*R('a',361.6,364.3))],
e3=[(0,0,*R('a',368.4,374.0)),(1,0,*R('a',376.4,379.0)),(1,1.5,*R('a',380.4,384.9))],
f1=[(0,0,*R('a',391.8,404.0,BON)),(0,2.8,*R('a',406.3,407.2,BON)),(1,0,*R('a',413.7,419.8,BON)),(1,1.6,*R('a',425.1,426.2,BON)),(2,0,*P('a','f-half',BON))],
f2=[(0,0,*R('a',429.0,433.0,BON)),(1,0,*R('a',433.2,436.3)),(1,1.6,*R('a',437.4,443.3,BON))],
f3=[(0,0,*R('a',447.2,449.0,BON)),(0,1.5,*R('a',451.2,453.9,BON)),(1,0,*R('a',457.2,460.0,DIA))],
f4=[(0,0,*R('a',463.2,465.4,BON)),(1,0,*R('a',467.0,470.9,BON))],
f5=[(0,0,*R('a',482.4,486.7,BON)),(1,0,*P('a','f-pack',TOP))],
g1=[(0,0,*R('a',498.9,501.3)),(1,0,*P('a','f-water1')),(1,1.2,*R('a',505.9,510.6)),(2,0,*P('a','f-water'))],
g2=[(0,0,*P('a','z-rim'))],
h1=[(0,0,*P('a','f-seat')),(1,0,*R('a',571.2,576.6,DIM))],
h2=[(0,0,*P('a','z-sizes',SEAT)),(1,0,*P('a','z-sizes',SEAT)),(2,0,*P('a','z-rim',RIM))],
h3=[(0,0,*P('a','z-sizes',CUP)),(1,0,*P('a','z-sizes',CUP))],
h4=[(0,0,*P('a','z-sizes',WASH)),(1,0,*P('a','z-rim',RIM))],
h5=[(0,0,*P('a','z-sizes',WASH)),(1,0,*P('a','z-rim',RIM))],
i1=[(0,0,*R('a',658.0,658.0)),(0,1.0,*R('a',661.2,662.9,TICK)),(1,0,*P('a','f-saved'))],
i2=[(0,0,*P('a','f-saved')),(1,0,*R('b',8.3,8.9,TICK)),(1,2.0,*P('b','f-trap')),(2,0,*P('b','z-thirty',(.22,.29,.36,.36)))],
i3=[(0,0,*R('b',30.6,32.0,TICK)),(0,2.0,*P('b','z-fifteen',WASH))],
j1=[(0,0,*P('b','f-back')),(1,0,*R('b',59.6,66.6)),(2,0,*P('b','f-up')),(3,0,*P('b','f-up',LOW))],
j2=[(0,0,*R('b',107.2,118.0)),(0,2.9,*R('b',120.2,121.6)),(1,0,*P('b','f-wopen')),(1,1.6,*R('b',125.9,131.9)),(1,4.6,*P('b','z-open'))],
j3=[(0,0,*P('b','f-last')),(1,0,*P('b','z-fifteen',WASH)),(1,5.9,*P('b','f-last'))])
EX={'e2.2':.6,'g2.0':.5,'h4.1':.6,'i2.2':1.0,'j2.1':1.6,'j3.1':2.4,'i3.0':.5}
voice=[]; items=[]; where={}; t=.8
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(x,n) in enumerate(V[l]): S.append(t); voice.append((f'{l}.{k}',0,n,t)); t+=n+GAP+EX.get(f'{l}.{k}',0)
    for k,o,r,a,b,v in A[l]: items.append([l,max(0,S[k]+o) if items else 0,r,a,b,v])
    t+=LINE-GAP
run=t; pic=[]; calm=[]
for i,(l,s,k,a,b,v) in enumerate(items):
    z=items[i+1][1] if i+1<len(items) else run
    assert z>s,(l,s,z)
    r=max(1,(b-a)/(z-s-.15)) if b>a else 1; e=min(z,s+(b-a)/r) if b>a else s
    if e>s: pic.append((k,a,b,s,e,v)); 
    if e>s and r>2: calm.append((s,e))
    if z-e>.001: pic.append((k,b,b,e,z,v))
    if r>3.2: print('fast',l,round(s,1),round(r,2))
    if z-e>6: print('still',l,round(z-e,1))
pic.append(('*card',0,0,run,run+4,F)); T_=run+4
print('length %d:%04.1f'%divmod(T_,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T_,pic=pic,voice=voice,where=where,notes=[],calm=calm),open('timeline.json','w'))
