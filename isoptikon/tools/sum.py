#!/usr/bin/python3 -I
# sum.py NAME... - one line per drawing: what the reader finds, short
import sys,os,collections
h=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[h,os.path.dirname(h)]; import isoptikon as i
def r(v): return round(v,3)+0.0
for f in sys.argv[1:]:
    o=i.read(open(f,'rb').read()); s=[]
    for x in o[1:]:
        c=x['class'][1:].replace('Obj','')
        t=c
        if 'points' in x: t+=' '+' '.join('%g,%g'%(r(a),r(b)) for a,b in x['points'])
        if 'radius' in x and c!='Point': t+=' r=%g'%r(x['radius'])
        if 'sweep' in x: t+=' sw=%g'%round(x['sweep']*180/3.141592653589793,2)
        if x.get('colour')!='#000080' and 'font' not in x: t+=' '+x.get('colour','')
        if 'pieces' in x: t+=' pieces=%s'%[len(p) for p in x['pieces']]
        if x.get('active'): t+=' ACTIVE'
        s.append(t)
    if len(s)>6: s=['%d objects: %s'%(len(s),dict(collections.Counter(q.split()[0] for q in s)))]+s[:4]
    print(os.path.basename(f)[:-4]+': '+' | '.join(s))
