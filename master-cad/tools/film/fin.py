import json
s=open('scripts/cut.py').read()
s=s.replace("return c or [(0,320,180,640,.1)]","return [(0,320,180,640,.1)]+sorted(c)")
s=s.replace("d=min(.06,d+.014/FPS) if quiet>1.5*FPS","d=min(.08,d+.03/FPS) if quiet>FPS")
s=s.replace("voice+=[(t0+(cum[a-1] if a else 0)/FPS,c) for a,c in says]","""u0=next((int(cum[a-1]) if a else 0 for a,c in says if c==e.get('start')),0); t0-=u0/FPS
        voice+=[(t0+(cum[a-1] if a else 0)/FPS,c) for a,c in says if (int(cum[a-1]) if a else 0)>=u0]""")
s=s.replace("for u in range(int(cum[-1])):","for u in range(u0,int(cum[-1])):")
s=s.replace("if fade and old is not None and u<fade*FPS else None\n            g=","if fade and old is not None and u-u0<fade*FPS else None\n            g=").replace("m=(old,min(1,(u+1)/(fade*FPS)))","m=(old,min(1,(u-u0+1)/(fade*FPS)))")
open('scripts/cut.py','w').write(s)
e=json.load(open('edit.json'))
e[1]['cam']=[[320,200,712],[320,200,672]]
e[2]['start']='b1'
e.insert(2,{"still":"shots/end_H.png","len":9.4,"say":"a3","fade":0.4,"cam":[[320,230,640],[230,296,370]]})
json.dump(e,open('edit.json','w'))
for n in ('I2','I3'):
    L=json.load(open(f'takes/{n}.json')); v=[x for x in L if x[1]=='say'][0][0]
    L.insert(-1,[v+200,'cam',320,290,340,.8]); json.dump(L,open(f'takes/{n}.json','w'))
