"""timeline.py - which moment of which recording is on the screen when, how close, and where each sentence starts. Writes timeline.json"""
import json
GAP,LINE=.25,.36; F=(0,0,640); MENU=(0,20,330); NAME=(430,0,210); DV=(130,225,330); LV=(0,0,465); TOP=(0,0,240); DOT=(34,290,100); ONE=(40,62,360); ST=(40,50,570); JOINT=(130,250,180); NEAR=(160,285,90); TOPS=(150,55,100); COUNT=(55,252,304)
V=json.load(open('voice/list.json'))
# line: [(sentence, seconds after its start, recording, from, to, view)]; plays from..to until the next entry, never slower than it was, then stands still
A=dict(
a1=[(0,-9,'t4',62.5,62.5,ST),(1,0,'t4',62.5,62.5,(30,62,360)),(2,0,'t4',62.5,62.5,ST)],
a2=[(0,0,'t1',1.1,2.4,F),(1,0,'t1',2.4,5.0,F),(2,0,'t1',5.9,12.6,NAME)],
a3=[(0,0,'t1',16.8,18.6,NAME),(1,0,'t1',20.4,22.3,F),(2,0,'t1',25.0,30.2,F)],
a4=[(0,0,'t1',30.3,34.1,F),(1,0,'t1',34.1,38.8,F)],
a5=[(0,0,'t1',47.8,49.4,F),(1,0,'t1',49.4,52.4,F),(1,2.6,'t1',52.4,53.2,DV)],
a6=[(0,0,'t1',57.2,60.4,F),(1,0,'t1',60.4,61.6,DV)],
b1=[(0,0,'t2',1.2,3.3,F),(1,0,'t2',3.8,5.4,MENU),(2,0,'t2',8.9,13.25,MENU),(2,2.6,'t2',19.4,21,F)],
b2=[(0,0,'t2',23.4,30.2,LV),(1,0,'t2',9.0,10.6,MENU),(2,0,'t6',13.5,20.6,MENU)],
b3=[(0,0,'t3',4.4,6.7,F),(1,0,'t3',7.1,8.4,MENU),(2,0,'t3',8.4,8.4,MENU),(3,0,'t3',8.4,9.3,MENU)],
b4=[(0,0,'t3',10.8,12.5,F),(0,1.8,'t3',14.8,17.9,MENU),(1,0,'t3',18.4,22.1,LV),(2,0,'t7',2.5,3.4,ONE),(2,1.7,'t7',8.5,8.9,ONE),(2,3.1,'t3',23.0,25.5,DOT)],
b5=[(0,0,'t3',27.0,28.3,LV),(1,0,'t3',28.3,29.5,LV),(2,0,'t3',29.5,32.3,LV)],
b6=[(0,0,'t3',33.2,35.9,LV),(1,0,'t3',35.9,38.7,LV),(3,-.1,'t3',37.85,37.85,TOP)],
b7=[(0,0,'t3',42.0,43.5,LV),(0,1.6,'t3',44.5,45.4,LV),(1,0,'t3',45.4,48.0,LV)],
b8=[(0,0,'t3',48.2,51.0,LV),(1,0,'t3',51.0,55.7,LV),(1,2.7,'t3',56.6,59.9,LV),(1,4.2,'t3',63.0,65.5,LV)],
b9=[(0,0,'t3',65.5,67.05,LV),(0,1.9,'t3',67.05,70.2,LV)],
c1=[(0,0,'t4',5.4,7.0,MENU),(0,1.2,'t4',13.4,15.4,MENU),(1,0,'t4',17.6,20.9,JOINT),(2,0,'t4',20.9,21.5,NEAR),(3,0,'t4',37.4,38.7,ST),(3,.75,'t4',59.0,60.0,ST)],
c2=[(0,0,'t4',60.0,62.4,ST),(1,0,'t4',62.4,62.5,TOPS),(3,0,'t4',62.5,62.6,ST)],
c3=[(0,0,'t5',9.0,11.5,ST),(1,0,'t5',11.5,16.3,ST),(1,2.4,'t5',16.3,18.3,ST),(1,3.8,'t5',22.0,26.3,ST)],
d1=[(0,0,'t5',37.2,38.0,ST),(1,0,'t5',38.0,44.3,ST),(2,0,'t5',55.0,62.1,ST)],
d2=[(0,0,'t5',62.2,62.3,ST),(1,0,'t5',73.4,81.6,ST)],
d3=[(0,0,'t6',2.8,5.6,LV),(0,1.4,'t6',20.8,21.4,MENU),(0,2.5,'t6',24.6,24.8,ST)],
d4=[(0,0,'t6',24.8,25,ST),(1,2.4,'t6',25,25,COUNT)])
TAIL=dict(b8=2.1,b9=.5,c1=.7,c3=1.0,d1=.2,d2=.6,d3=.9)
voice=[]; items=[]; where={}; t=.8
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(x,n) in enumerate(V[l]): S.append(t); voice.append((f'{l}.{k}',0,n,t)); t+=n+GAP
    for k,o,rec,a,b,v in A[l]: items.append([l,max(0,S[k]+o),rec,a,b,v])
    t+=LINE-GAP+TAIL.get(l,0)
said=max(v[3]+v[2] for v in voice); run=said+.3; STILL=2.0
pic=[]
for i,(l,s,rec,a,b,v) in enumerate(items):
    e=items[i+1][1] if i+1<len(items) else run; assert e>s,(l,s,e)
    r=max(1,(b-a)/(e-s)) if b>a else 1; m=min(e,s+(b-a)/r) if b>a else s
    if m>s: pic.append((rec,a,b,s,m,v))
    if e-m>.001: pic.append((rec,b,b,m,e,v))
    if r>2.3: print('fast',l,round(r,2))
    if e-m>3: print('still',l,round(e-m,1))
pic.append(('t6',25,25,run,run+STILL,ST)); T=run+STILL; pic.append(('*card',0,0,T,T+4,F)); T+=4
G=sorted(voice,key=lambda v:v[3]); print('longest silence',max(round(b[3]-a[3]-a[2],2) for a,b in zip(G,G[1:])))
print('length %d:%04.1f'%divmod(T,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T,pic=pic,voice=voice,where=where),open('timeline.json','w'))
