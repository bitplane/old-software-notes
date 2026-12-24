"""timeline.py - which moment of which recording is on the screen when, how close, and where each sentence starts. Writes timeline.json"""
import json
GAP,LINE=.25,.36; F=(0,0,640); PUMP=(10,30,560); PIN=(165,20,320)
V=json.load(open('voice/list.json')); UP,DOWN=15.72,15.2       # moments of t7 when the picture is complete
# line: [(sentence, seconds after its start, recording, from, to, view)]; plays from..to until the next entry, never slower than it was, then stands still
A=dict(
a1=[(0,-9,'t4',79.2,79.2,PUMP),(1,0,'t4',79.2,79.2,(260,60,300)),(2,0,'t4',79.2,79.2,(235,70,200))],
a2=[(0,0,'t7',8.35,14.3,PUMP),(2,-.1,'t1',1.3,3.3,(242,241,160)),(2,2.0,'t1',3.5,4.4,F)],
a3=[(0,0,'t8',1.3,2.6,F),(1,0,'t8',2.6,6.0,(280,12,260)),(1,2.55,'t8',10.9,None,(400,300,240))],
b1=[(0,0,'t1',18.4,20.6,F),(1,0,'t1',20.6,22.7,F),(2,0,'t1',22.7,29.3,F)],
b2=[(0,0,'t1',31.0,35.4,F),(1,0,'t1',35.4,36.9,F),(2,0,'t1',36.9,46.0,F)],
b3=[(0,0,'t2',1.6,6.6,F),(1,0,'t2',6.6,9.4,F),(2,0,'t2',9.4,10.7,(60,17,400)),(3,0,'t2',10.7,12.0,(60,17,400)),(4,0,'t2',12.0,14.9,F)],
b4=[(0,0,'t2',21.6,26.3,F),(1,0,'t2',31.6,40.6,F)],
b5=[(0,0,'t2',42.4,45.0,F),(1,0,'t2',45.0,53.6,F),(2,-.2,'t2',53.6,54.6,(80,270,240)),(3,0,'t2',60.4,68.6,F)],
c1=[(0,0,'t3',2.4,6.6,F),(1,0,'t3',6.6,19.6,F)],
c2=[(0,0,'t3',22.6,25.5,F),(1,0,'t3',25.5,33.2,F),(2,0,'t3',34.6,41.6,F)],
c3=[(0,0,'t3',55.2,65.8,F),(1,0,'t3',68.7,73.2,F),(2,0,'t3',73.2,78.4,(190,90,320)),(2,1.75,'t3',85.0,88.6,(190,90,320)),(3,0,'t3',95.9,101.4,(190,60,320))],
d1=[(0,0,'t4',7.6,16.2,F),(1,0,'t4',16.2,24.2,F)],
d2=[(0,0,'t4',32.0,36.9,F),(1,0,'t4',36.9,43.2,F),(2,0,'t4',45.0,45.3,(150,80,340))],
d3=[(0,0,'t4',49.0,53.2,PIN),(1,0,'t4',58.6,65.2,PIN)],
d4=[(0,0,'t4',66.4,66.8,(120,80,440)),(1,0,'t4',66.8,69.4,F),(2,0,'t4',69.4,71.4,F),(3,0,'t4',71.4,76.8,(90,215,280))],
e1=[(0,0,'t6',1.6,3.6,F),(1,0,'t6',3.6,6.9,(110,17,420))],
e2=[(0,0,'t5',5.5,12.3,(60,150,400)),(2,0,'t6',10.6,13.7,(110,17,420)),(3,0,'t6',13.7,16.2,F)],
e3=[(0,0,'t6',18.0,22.2,F),(1,0,'t6',22.2,28.4,F),(2,0,'t6',28.4,30.6,F)],
e4=[(0,0,'t6',31.8,34.8,F),(1,0,'t6',35.0,37.6,(170,70,340)),(1,1.5,'t6',44.0,46.8,(170,70,340))],
e5=[(0,0,'t6',49.6,50.2,F),(1,0,'t6',50.6,53.4,F),(2,0,'t6',53.4,58.5,F),(2,2.6,'t6',58.5,62.0,(70,190,280))],
f1=[(0,0,'t6',64.2,66.4,F),(1,0,'t6',66.4,70.0,(0,300,240))],
f2=[(0,0,'t7',2.9,6.1,F),(1,0,'t7',6.1,None,F)],
f3=[(0,0,'t7',DOWN,DOWN,PUMP),(1,-.1,'t7',UP,UP,PUMP),(2,-.1,'t7',UP,None,PUMP)],
f4=[(0,0,'t7',30.9,33.9,F),(1,0,'t7',33.9,38.2,F)],
g1=[(0,0,'t7',39,39,F),(1,0,'t7',39,39,(250,40,320))],
g2=[(0,0,'t7','end',18.6,PUMP)])
TAIL=dict(b2=.8,b4=.3,b5=.3,c3=.5,f3=3,g2=0); RATE={}
voice=[]; items=[]; where={}; t=1.0
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(x,n) in enumerate(V[l]): S.append(t); voice.append((f'{l}.{k}',0,n,t)); t+=n+GAP
    for k,o,rec,a,b,v in A[l]: items.append([l,max(0,S[k]+o),rec,a,b,v])
    t+=LINE-GAP+TAIL.get(l,0)
said=max(v[3]+v[2] for v in voice); run=said+.3; STILL=3.0
pic=[]
for i,(l,s,rec,a,b,v) in enumerate(items):
    e=items[i+1][1] if i+1<len(items) else run
    if a=='end': a=b-(e-s)
    if b is None: b=a+e-s
    r=max(1,(b-a)/(e-s)) if b>a else 1; m=min(e,s+(b-a)/r); pic.append((rec,a,a+(m-s)*r,s,m,v)); 
    if e-m>.001: pic.append((rec,a+(m-s)*r,a+(m-s)*r,m,e,v))
    if r>2.6: print('fast',l,round(r,2))
    if l not in('f2','f3') and e-m>2.5: print('still',l,round(e-m,1))
pic.append(('t7',18.6,18.6,run,run+STILL,PUMP)); T=run+STILL; pic.append(('*card',0,0,T,T+4,F)); T+=4
print('length %d:%04.1f'%divmod(T,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T,pic=pic,voice=voice,where=where),open('timeline.json','w'))
