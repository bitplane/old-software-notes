#!/usr/bin/env python3
"""check.py FILE - compares a saved scene with the plan, item by item, and leaves nothing out"""
import sys,os,importlib.util
P=os.path.expanduser('~/tmp/3d-editor-learn/tools/3d-editor.py'); sp=importlib.util.spec_from_file_location('r',P); r=importlib.util.module_from_spec(sp); sp.loader.exec_module(r)
UP=int(sys.argv[2]) if len(sys.argv)>2 else 130
s=r.Scene(open(sys.argv[1],'rb').read()); bad=0
def say(ok,t):
    global bad; bad+=not ok; print('ok ' if ok else '!! ',t)
name=lambda e: None if e['colour'] is None else s.colours[e['colour']]['name']
PLAN=dict(shade=([(-400,-300),(-150,300),(0,300)],16,(200,)*3,'Shade',(0,UP,0)),bulb=([(0,250),(-200,150),(-250,0),(-200,-150),(0,-250)],12,(40,)*3,'Bulb',(0,UP,0)),
 cord=([(-100,0),(-100,50),(-50,50),(-50,250),(-500,250),(-500,300),(0,300)],8,(50,1200,50),'Cord',(0,UP,0)),stool=([(-150,0),(-50,50),(-50,350),(-200,400),(-200,450),(0,450)],12,(400,)*3,'Stools',(0,0,0)),
 table=([(-350,-450),(-350,-400),(-50,-350),(-50,200),(-500,250),(-500,300),(0,300)],16,(400,)*3,'Wood',(0,-420,0)))
def sweep(e,n):
    pts,faces,sc,col,pos=PLAN[n]; w,h=e.get('size',(0,0)); got=[e['points'][i*(w+1)][:2] for i in range(h+1)] if e['kind']==8 else None
    ok=got is not None and w==faces and len(got)==len(pts) and all(abs(a-c)<=2 and abs(b-d)<=2 for (a,b),(c,d) in zip(got,pts))
    say(ok,f'{n}: outline {got}, {w} faces'); say(tuple(e['scale'])==sc and tuple(e['pos'])==pos and name(e)==col and not any(e['turn']),f"{n}: scale {e['scale']} at {e['pos']} colour {name(e)}")
O=dict(s.objects); say([n for n,_ in s.objects]==['Root','Stool','Kitchen'],f'objects {[n for n,_ in s.objects]}')
R=O['Root']; say([e['kind'] for e in R]==[8,8,4,8,3],f"Root: {[r.KIND[e['kind']] for e in R]}")
for e,n in zip([R[0],R[1],R[3]],('bulb','cord','shade')): sweep(e,n)
say(tuple(R[2]['pos'])==(-350,700+UP,-450),f"lamp at {R[2]['pos']}"); say(R[4].get('ref')==2 and tuple(R[4]['pos'])==(0,UP,0),'Kitchen in Root')
say(len(O['Stool'])==1,'one item in Stool'); sweep(O['Stool'][0],'stool'); K=O['Kitchen']; say(len(K)==6,f'{len(K)} items in Kitchen'); sweep(K[0],'table')
say([tuple(e['pos']) for e in K[1:5]]==[(-270,-600,0),(270,-600,0),(0,-600,-270),(0,-600,270)] and all(e.get('ref')==1 for e in K[1:5]),'four stools in place')
say([p[:3] for p in K[5]['points']]==[(-700,-600,-500),(-700,-600,1500),(700,-600,1500),(700,-600,-500)] and name(K[5])=='Floor',f"floor {K[5]['points']} {name(K[5])}")
say(not s.odd,f'reader: {s.odd or "nothing odd"}'); print('viewer',s.viewer); print('left over:',[(a,b) for a,b in s.left if any(b) and 'name' not in a])
sys.exit(bad>0)
