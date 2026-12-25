"""timeline.py - which moment of which recording is on the screen when, how close, and where each sentence starts. Writes timeline.json"""
import json,sys
GAP,LINE=.25,.4; V=json.load(open('voice/list.json')); EV={}
def e(step,key='',n=0,r='t1',d=0):
    "the time when, in this step, the n-th click or text that begins with key was made"
    if r not in EV: EV[r]=json.load(open(f'rec/{r}.json'))
    L=EV[r]; i=next(k for k,(t,c) in enumerate(L) if c=='>'+step); j=next(k for k in range(i+1,len(L)) if L[k][1][0]=='>')
    if key=='end': return L[j][0]+d
    return ([t for t,c in L[i:j] if c.startswith(key)] if key else [L[i][0]])[n]+d
# views: left and top place on the Acorn's screen, and how many times enlarged
N=(64,64,2); TI=(64,28,2); P=(-160,-14,2); LOW=(64,228,2); TOOL=(60,150,4); LOCK=(345,340,4); EYE=(252,187,4); WIDE=(232,142,3); EDGE=(420,250,8); BULB=(312,147,4)
Q='n:390,150'      # the menu that leads to Preview
def key(st): return e(st,'k:space')
def pic(st): return key(st)-.4
A=json.loads('{}')
def build():
  sw='c:223,341'
  return dict(
  a1=[(0,0,pic('J2'),pic('J2'),P),(1,0,pic('G2'),pic('G2'),P),(2,0,e('F3','end')-1,e('F3','end')-1,N)],
  a2=[(0,0,e('S0',r='t2'),e('S0',r='t2'),TI,'t2'),(1,0,e('S0','c:223',r='t2')-1,e('S0','c:223',r='t2')-1,(150,28,4),'t2'),(2,0,e('S0','c:223',r='t2')-.6,e('S0','c:223',r='t2')+1.2,TOOL,'t2'),(2,1.7,e('S0','n:',r='t2')+.1,e('S0','k:Esc',r='t2')-.1,N,'t2'),(3,0,e('S0','k:Esc',r='t2')-.1,e('S0','k:Esc',r='t2')+.6,N,'t2')],
  b1=[(0,0,e('A',sw)-.9,e('A',sw)+1.2,TOOL),(1,0,e('A','c:585,581')-.8,e('A','c:585,581')+1.2,LOCK)],
  b2=[(0,0,e('A','c:585,581')+1.2,e('A','c:352')-.2,N),(1,0,e('A','c:352')-.2,e('A','c:352')+1,N),(2,0,e('A','c:352')+1,e('A','c:378')-.1,N),(3,0,e('A','c:378')-.1,e('A','c:695')+1.1,N)],
  b3=[(0,0,e('A','c:695')+1.1,e('A','c:188,137')-.1,N),(1,0,e('A','c:188,137')-.1,e('A','k:Return',2)+.6,N),(2,0,e('A','k:Return',2)+.6,e('A','k:Return',2)+.6,N)],
  b4=[(0,0,e('B',sw)+.5,e('B','c:695')+1,N),(1,0,e('B','k:Return',2)+.7,e('B','k:Return',2)+.7,BULB)],
  b5=[(0,0,e('B','c:223,239')-.6,e('B','c:608')-.1,N),(1,0,e('B','c:630')-.35,e('B','c:630')-.35,LOW),(2,0,e('B','c:608')-.5,e('B','c:612,350')-.3,LOW),(3,0,e('B','c:612,350')-.3,e('B','c:580,549')+.6,N),(4,0,e('B','c:608',1)-.6,e('B','end')-.7,LOW),(4,2.15,e('C',sw)+1.5,e('C','c:695')+1,N),(4,4.0,e('C','k:Return',2)+.8,e('C','k:Return',2)+.8,N)],
  c1=[(0,0,e('D','c:188,205')-.9,e('D','c:188,205')+.4,N),(1,0,e('D','c:188,205')+.4,e('D','k:Return',0)+.6,N),(2,0,e('D',sw)+1.2,e('D','c:695')+1.1,TI)],
  c2=[(0,0,e('E1',sw)+1.2,e('E1','c:695')+1.1,TI),(1,0,e('E1','c:388,601')-.3 if 0 else e('E1','end')-9.5,e('E1','end')-.8,TI)],
  c3=[(0,0,e('E2')+.3,e('E2','k:Return',2)+.5,N),(1,0,e('E2','k:Return',5)+.6,e('E2','k:Return',5)+.6,N),(1,.9,e('E2','k:Return',8)+.6,e('E2','k:Return',8)+.6,N),(1,1.8,e('E2','k:Return',9)-1,e('E2','end')-.8,N)],
  d1=[(0,0,e('E2','end')-.7,e('E2','end')-.7,N),(1,0,e('E2','end')-.7,e('E2','end')-.7,(232,156,3))],
  d2=[(0,0,e('E2','end')-.7,e('E2','end')-.7,(312,247,4)),(1,0,e('E2','end')-.7,e('E2','end')-.7,N)],
  d3=[(0,0,e('F1','c:188,307')-1.2,e('F1','c:188,307')+.7,N),(1,0,e('F1','k:Return',5)-.4,e('F1','c:223,239')-.2,N),(2,0,e('F1','c:223,239')-.2,e('F1','c:223,239')-.2,EYE)],
  d4=[(0,0,e('F2','c:223,239')-.4,e('F2','c:223,239')-.2,WIDE)],
  e1=[(0,0,e('F3','k:F6')-.9,e('F3','k:F6')+.7,N),(1,0,e('F3','end')-1,e('F3','end')-1,EYE)],
  e2=[(0,0,e('F3','end')-1,e('F3','end')-1,EYE),(1,0,e('F3','end')-1,e('F3','end')-1,WIDE),(2,0,e('F3','end')-1,e('F3','end')-1,(392,210,6))],
  e3=[(0,0,e('F3','end')-1,e('F3','end')-1,N)],
  f1=[(0,0,e('F3','end')-1,e('F3','end')-1,BULB),(1,0,e('G1')+.3,e('G1','k:Delete')-.2,N),(2,0,e('S2','k:space',r='t3')-.4,e('S2','k:space',r='t3')-.4,P,'t3'),(3,0,e('G1','k:Delete')-.8,e('G1','k:Delete')+.8,N)],
  f2=[(0,0,e('G2','c:223,205')-.4,e('G2','c:405',0)-.2 if 0 else e('G2','k:Shift')-.3,N),(1,0,e('G2','k:Shift')-.3,e('G2','k:Shift')+.6,N)],
  f3=[(0,0,e('G2',Q)-.4,e('G2','c:492,376')-.1,N),(1,0,e('G2','c:188,273')-.3,e('G2','k:Return',2)+.5,N),(2,0,pic('G2'),pic('G2'),P)],
  g1=[(0,0,key('G2')+1.6,key('G2')+1.9,N),(1,0,e('H1','c:564',0)-.6,e('H1','g:')-.5,N),(2,0,e('H1','g:')-.5,e('H1','c:378')-.1,N)],
  g2=[(0,0,e('H1','c:378')-.1,e('H1','k:Return',2)+.6,N),(1,0,e('H1','c:223,239')+.4,e('H1','end')-.8,N)],
  g3=[(0,0,e('H2','k:Shift')-.4,e('H2','c:492,376')-.1,N),(1,0,pic('H2'),pic('H2'),P),(1,3.3,pic('H2'),pic('H2'),('two',pic('G2'),pic('H2')))],
  g4=[(1,0,pic('H2'),pic('H2'),P)],
  h1=[(0,0,e('I1','c:528,576')-.5,e('I1','end')-1.0,N),(1,0,e('I1','end')-1,e('I1','end')-1,EDGE)],
  h2=[(0,0,e('I1','end')-1,e('I1','end')-1,(392,220,6)),(1,0,e('I1','end')-1,e('I1','end')-1,WIDE),(2,0,e('I1','end')-1,e('I1','end')-1,N)],
  i1=[(0,0,e('J1','k:Delete',0)-1,e('J1','k:Delete',1)+.7,N),(0,2.6,e('J1b','k:Return',9)-1.2,e('J1b','k:Return',11)+.6,N),(1,0,e('J1c','k:Control')-.5,e('J1c','end')-.8,N),(2,0,e('J2','c:223,205')+.6,e('J2','k:Shift')+.6,N)],
  i2=[(0,0,e('J2',Q)-.3,e('J2','c:492,376')-.1,N),(0,1.0,pic('J2'),pic('J2'),P)],
  j1=[(0,0,e('K','k:F3')-.6,e('K','g:')-.3,(64,150,2)),(0,3.4,e('K','g:')-.3,e('K','end')-.9,(64,150,2))],
  j2=[(0,0,e('K','end')-.9,e('K','end')-.9,(64,150,2)),(1,0,e('J1c','end')-.9,e('J1c','end')-.9,(312,107,4)),(2,0,e('J1c','end')-.9,e('J1c','end')-.9,N),(2,2.35,pic('J2'),pic('J2'),P)])
A=build()
EX={'b5.4':3.2,'f3.2':2.4,'g3.1':5.6,'i2.0':2.2,'j2.2':3.0}
voice=[]; items=[]; where={}; t=1.0
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(x,n) in enumerate(V[l]): S.append(t); voice.append((f'{l}.{k}',0,n,t)); t+=n+GAP+EX.get(f'{l}.{k}',0)
    for k,o,a,b,v,*r in A[l]: items.append([l,max(0,S[k]+o) if items else 0,r[0] if r else 't1',a,b,v])
    t+=LINE-GAP
run=t; pic_=[]
for i,(l,s,rec,a,b,v) in enumerate(items):
    z=items[i+1][1] if i+1<len(items) else run
    assert z>s,(l,s,z)
    r=max(1,(b-a)/(z-s)) if b>a else 1; m=min(z,s+(b-a)/r); pic_.append((rec,a,a+(m-s)*r,s,m,v))
    if z-m>.001: pic_.append((rec,b,b,m,z,v))
    print(l,f'{s:.1f}-{z:.1f} {rec} {a:.1f}-{b:.1f}',f'x{r:.1f}' if r>1.01 else '',f'still {z-m:.1f}' if z-m>.05 else '')
pic_=[p for p in pic_ if p[4]>p[3]]
pic_.append(('*card',0,0,run,run+4,N)); T=run+4
print('length %d:%04.1f'%divmod(T,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T,pic=pic_,voice=voice,where=where),open('timeline.json','w'))
