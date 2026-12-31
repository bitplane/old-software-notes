import sys, math, os, glob
sys.path.insert(0, sys.argv[1] if len(sys.argv)>1 else '..')
import cad3d
g={}; exec(open('spec.py').read().replace("if __name__ == '__main__':",'if False:'), g)
def treat(px, py, t):
    f,a,b,gm,ix,iy,iz = t; a,b,gm = map(math.radians,(a,b,gm))
    x,y,z = px+px*f, py+py*f, 0.0
    x,y = x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)
    y,z = y*math.cos(b)+z*math.sin(b)+iy, -y*math.sin(b)+z*math.cos(b)
    x,z = x*math.cos(gm)+z*math.sin(gm)+ix, -x*math.sin(gm)+z*math.cos(gm)+iz
    return x,y,z
def end(p): return p[1] if p[0]=='arc' else p
def outline(o):     # list of points or ('arc', start, end, h)
    r=[o[0]]
    for q in o[1:]:
        if len(q)==3: r.append(('arc', q[:2], q[2]))
        elif q!=end(r[-1]): r.append(q)            # U on the spot adds nothing
    return r+[o[0]] if end(r[-1])!=o[0] else r      # nor does E
def wrap(v): return ((v+32768)%65536-32768)
def find(n):
    new=[f for f in os.listdir('x/'+n) if f.endswith('.BIN') and f not in open('orig.lst').read().split()]
    pts=[f for f in new if f.endswith('1.BIN') is False and f[:-4]+'1.BIN' in new]
    assert len(pts)==1,(n,new)
    return pts[0]
def check(d):
    n=d['name']; f=find(n); b=cad3d.read(f'x/{n}/{f}', f'x/{n}/{f[:-4]}1.BIN')
    probs=[]; arcs=[]; worst=0; rounds={'round':0,'trunc':0}; exp_n=0
    if len(b['objects'])!=len(d['objs']): probs.append('objects %d'%len(b['objects']))
    for k,(o,got) in enumerate(zip(d['objs'], b['objects'])):
        line=outline(o['outline'])
        if len(got)!=len(o['planes']): probs.append('obj %d planes %d'%(k,len(got)))
        for j,(pl,gp) in enumerate(zip(o['planes'],got)):
            for i,q in pl.get('moves',{}).items():
                line[i]=q
                if i==len(line)-1: line[0]=q
            t=pl['t']
            if n=='RECTIFY' and j==0: line2=list(line); line2[1]=(50,50)
            else: line2=line
            gi=0
            for p in line2:
                if p[0]=='arc':
                    seg=gp[gi:gi+21]; gi+=21
                    prev=line2[[id(v) for v in line2].index(id(p))-1]; st=prev[1] if prev[0]=='arc' else prev; en=p[1]
                    nxt=(line2+[(0,0)])[[id(v) for v in line2].index(id(p))+1]
                    if gi<len(gp) and gp[gi]==seg[-1] and (nxt[0]!="arc" or (gi+1<len(gp) and gp[gi+1]==gp[gi])): seg=seg+[gp[gi]]; gi+=1
                    arcs.append(len(seg))
                    for q,w in ((seg[0],st),(seg[-1],en)):
                        e=treat(*w,t); worst=max(worst,max(abs(u-v) for u,v in zip(q,e)))
                    continue
                if gi>=len(gp): probs.append('short plane'); break
                e=treat(*p,t); q=gp[gi]; gi+=1
                for u,v in zip(q,e):
                    worst=max(worst,abs(u-wrap(round(v*10))/10) if abs(v*10)>32767 else abs(u-v))
                    s=v*10
                    if abs(s-round(s))>1e-6 and abs(s)<32767:
                        if abs(u*10-round(s))<1e-6: rounds['round']+=1
                        if abs(u*10-math.trunc(s))<1e-6: rounds['trunc']+=1
            if gi!=len(gp): probs.append('obj %d plane %d: %d points, expected %d'%(k,j,len(gp),gi))
    return b, worst, rounds, probs, arcs
if __name__=='__main__':
    tot={'round':0,'trunc':0}
    for d in g['LIST']:
        if not os.path.exists('out/%s.mfm'%d['name']): print(d['name'],'NO FILE'); continue
        try: b,w,r,p,arcs=check(d)
        except Exception as e: print(d['name'],'ERR',repr(e)); continue
        for k in r: tot[k]+=r[k]
        if arcs: print(d['name'],'arc point counts',arcs[:8],'points',b['points'])
        if w>0.051 or p: print(d['name'],'worst %.3f'%w,p[:3])
    print(tot)
