#!/usr/bin/env python3
"""edread.py FILE... - reads Easy Draft drawings (DWn) and object files (OBJn) and lists what is in them.
Run with python3 -I. Positions are in the file's unit (and in screen dots where the sheet width is known), x right,
y down. Objects are put where their entry in the head says, not where the chain of items would lead."""
import math,sys

def read(path):
    L=open(path,'rb').read().decode('cp437').replace('\r','').split('\n')
    while L and L[-1].strip() in('','\x1a'): L.pop()
    if L[0].strip() in('FT.','IN.'): across,unit,objs,i=None,L[0].strip(),[],1       # object file
    else:
        across,unit,n,i=float(L[0]),L[1].strip(),int(L[2]),3; objs=[]
        for _ in range(n):
            x,y,hidden,dist=(float(v) for v in L[i:i+4]); objs.append(dict(x=x,y=y,hidden=hidden,dist=dist,name=L[i+4])); i+=5
    v=[float(q) for q in L[i:]]
    if len(v)%4: raise ValueError('items are not in fours')
    return dict(across=across,unit=unit,objects=objs,items=[tuple(v[k:k+4]) for k in range(0,len(v),4)])

def approx_length(dx,dy):
    """the program's own length for a step"""
    l,s=max(abs(dx),abs(dy)),min(abs(dx),abs(dy)); return l+s*s/(2.5*l) if l else 0

def step(a,L):
    """the true step (dx right, dy down) for a stored angle and length, which are the program's own approximation"""
    a%=360; q=int(a//45); r=a-45*q if q%2==0 else 45*(q+1)-a       # r: 0 to 45, away from the nearest axis
    t=(-45+math.sqrt(2025+56*r))/28 if r<=26 else (59-math.sqrt(3481-56*r))/28
    l=L/(1+t*t/2.5); s=l*t; ax=((q+1)//2)%4                        # 0 up 1 right 2 down 3 left
    side=1 if q%2==0 else -1
    ux,uy=[(0,-1),(1,0),(0,1),(-1,0)][ax]; return l*ux-side*s*uy, l*uy+side*s*ux

def walk(d):
    """[(object index, colour, type, start, end)]; object 0 is the main drawing"""
    dpu=640/d['across'] if d['across'] else None
    out=[]; pen=(0.0,0.0); obj=0; blocks=0; saved=None
    for n,(a,L,c,t) in enumerate(d['items']):
        c,t=int(c),int(t)
        if t==0 and n and d['objects']:                             # an object begins
            blocks+=1; obj=blocks; saved=pen; o,first=d['objects'][obj],d['objects'][0]
            dx,dy=(o['x']-first['x'])/dpu,(o['y']-first['y'])/dpu; k=o['dist']/approx_length(dx,dy) if (dx or dy) else 0
            pen=(dx*k,dy*k)
        if t==6 and saved is not None: pen=saved; saved=None
        dx,dy=step(a,L) if t!=7 else (0,0); end=(pen[0]+dx,pen[1]+dy)
        out.append((obj,c,t,pen,end)); pen=end
        if t==6: obj=0
    return out

KIND={0:'first',1:'line',2:'circle',3:'arc start',4:'arc end',6:'object end',7:'fill',9:'wall 4.5in',10:'wall 6.5in',11:'board 1.5in',12:'board 3.5in'}
if __name__=='__main__':
    for p in sys.argv[1:]:
        d=read(p); dpu=640/d['across'] if d['across'] else 1
        print(f"== {p.split('/')[-1]}: across {d['across']} {d['unit']}")
        for o in d['objects'][1:]: print(f"   object {o['name']!r}: entry {o['x']:g},{o['y']:g} distance {o['dist']:g} hidden {o['hidden']:g}")
        for obj,c,t,a,b in walk(d):
            print(f"   obj{obj} {KIND.get(t,t):11} colour {c:2}  {a[0]*dpu:7.1f},{a[1]*dpu:6.1f} -> {b[0]*dpu:7.1f},{b[1]*dpu:6.1f}")
