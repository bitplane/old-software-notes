#!/usr/bin/env python3
"""check.py FINE_DIR - reads every file of the set and compares it with the numbers that were typed (worked out here, from
the same description that made the drawings). Needs dcread.py (the reader) and gen.py beside it."""
import sys,os,re,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import gen,dcread
F=sys.argv[1] if len(sys.argv)>1 else "."
def rot(p,a,b,c):   # degrees about x,y,z as typed in ROTATE; the program turns about z first, then y, then x
    x,y,z=p; A,B,C=(math.radians(v) for v in(c,b,a))
    x,y=x*math.cos(A)+y*math.sin(A),y*math.cos(A)-x*math.sin(A)
    x,z=x*math.cos(B)+z*math.sin(B),z*math.cos(B)-x*math.sin(B)
    y,z=y*math.cos(C)-z*math.sin(C),y*math.sin(C)+z*math.cos(C)
    return [x,y,z]
def clip(l,box,inside):   # parts of a line inside or outside a box, for Window and Hole
    p,q,a=l; t0,t1=0.0,1.0
    for i in range(3):
        d=q[i]-p[i]
        if d==0:
            if not box[i]<=p[i]<=box[i+3]: t0,t1=1,0
        else:
            u,v=sorted(((box[i]-p[i])/d,(box[i+3]-p[i])/d)); t0,t1=max(t0,u),min(t1,v)
    at=lambda t:[p[i]+(q[i]-p[i])*t for i in range(3)]
    if inside: return [(at(t0),at(t1),a)] if t1>t0 else []
    if t1<=t0: return [l]
    return ([(p,at(t0),a)] if t0>0 else [])+([(at(t1),q,a)] if t1<1 else [])
def expect(name):
    """-> elements: [[(start,end,(colour,width,shape,style))]], or None where the program makes the numbers (letters, curve fit)"""
    body=gen.D[name][0]
    if name.startswith('txt') or name=='fit1': return None
    E=[]; cur=None; it=iter(body); 
    for s in it:
        w=s.split()
        if w[0]=='BEGIN_NEW_ELEMENT': E.append([]); cur=len(E)-1
        elif w[0]=='APPEND' and '|' not in s:
            v=[float(x) for x in w[1:7]]; E[cur].append((v[:3],v[3:],tuple(int(x)&255 for x in w[7:])))
        elif w[0]=='POLYGON':
            t,d,r=int(w[1]),int(w[2]),float(w[3]); P=[[r*math.cos(2*math.pi*k/t),r*math.sin(2*math.pi*k/t),0] for k in range(d+1)]
            E.append([(P[k],P[k+1],(15,1,0,0)) for k in range(d)]); cur=len(E)-1
        elif w[0]=='LOAD': E.append(list(expect('ell')[0])); cur=len(E)-1
        elif w[0]=='JOIN_ELEMENTS': E[0]=E.pop(1)+E[0]   # the second one's lines come first
        elif w[0]=='DELETE_LINE': del E[cur][int(w[1])-1]
        elif w[0]=='#':
            i,op=int(w[1])-1,w[2]
            def each(f): E[i]=[(f(p),f(q),a) for p,q,a in E[i]]
            if op=='OFFSET': each(lambda p:[p[k]+float(w[4+k]) for k in range(3)])
            elif op=='ROTATE': each(lambda p:rot(p,*map(float,w[4:7])))
            elif op=='MAGNIFY': each(lambda p:[p[k]*float(w[4+k]) for k in range(3)])
            elif op=='FLIP': each(lambda p:[-p[0],p[1],p[2]])
            elif op=='ERASE_ELEMENT': del E[i]
            elif op=='WINDOW_ELEMENT':   # the part inside becomes a new element, the old one stays
                box=[float(x) for x in w[4:10]]; E.append([m for l in E[i] for m in clip(l,box,True)]); cur=len(E)-1
            elif op=='HOLE_ELEMENT':   # made by keys (2, H), old element erased
                x1,y1,z1,x2,y2,z2=[float(x) for x in w[4:10]]; B=1e18
                # the program makes a hole from four windows (above, below, left, right) and joins them
                bands=([-B,-B,-B,B,y1,B],[-B,y2,-B,B,B,B],[-B,y1,-B,x1,y2,B],[x2,y1,-B,B,y2,B])
                E[i]=[m for box in bands for l in E[i] for m in clip(l,box,True)]
            elif op!='CENTER': raise SystemExit('check.py does not know '+s)
        elif w[0]=='LET' and '|I = 0' in s:
            E=[[([k*.125-1.875,-1,0],[k*.125-1.875,1,0],(15,1,0,0))] for k in range(30)]; break
    return E
def flat(E): return [l for e in E for l in e]
def same(got,exp,scale=1,tol=1e-6,dims=3,ordered=True):
    if len(got)!=len(exp): return f'{len(got)} lines, not {len(exp)}'
    g=[(c,a) for c,a in got]; e=[([v*scale for v in p[:dims]+q[:dims]],a) for p,q,a in exp]
    if not ordered: g.sort(key=lambda t:[round(v,3) for v in t[0]]); e.sort(key=lambda t:[round(v,3) for v in t[0]])
    for (c,a),(c2,a2) in zip(g,e):
        if any(abs(u-v)>tol*max(1,abs(v)) for u,v in zip(c,c2)): return f'numbers differ: {[round(v,6) for v in c]} not {[round(v,6) for v in c2]}'
        if a and a2 is not None and tuple(a[:4])!=a2: return f'attributes {a[:4]} not {a2}'
    return ''
def dxf(fn):
    t=open(fn,encoding='latin1').read().split('\n'); t=[x.strip() for x in t]; out=[]; i=0
    while i<len(t):
        if t[i]=='LINE':
            v={t[j]:t[j+1] for j in range(i+1,i+11,2)}; out.append(([float(v[k]) for k in('10','20','11','21')],()))
        i+=1
    return out
def main():
    bad=[]; notes=[]; count=0
    for name in gen.D:
        f=f'{F}/{name}'
        if not os.path.exists(f+'.3d'): continue
        es=gen.D[name][1]; exp=expect(name)
        quick=dcread.read(f+'.3d')[1]; count+=1
        def chk(label,msg):
            if msg: bad.append(f'{name} {label}: {msg}')
        # tol: sines are good to about 7 figures; Window and Hole cut to within 0.00005
        cut=name in('gridwin','gridhol','gridcut'); tol=1e-4 if cut else 5e-7
        if exp is not None: chk('3d',same(quick,flat(exp),tol=tol,ordered=name!='gridhol'))
        ref=[(c[:3],c[3:],tuple(a)) for c,a in quick]
        real=f+'-real.3d'; chk('real',same(dcread.read(real)[1],ref,tol=1e-9))
        chk('asc',same(dcread.read(f+'.asc')[1],ref,tol=5e-7)); count+=2
        if os.path.exists(f+'.2d'): chk('2d',same(dcread.read(f+'.2d')[1],ref,scale=240,tol=1e-6,dims=2)); count+=1
        for r,label in ((f'{F}/reopened/{name}.asc','reopened'),):
            if os.path.exists(r): chk(label,same(dcread.read(r)[1],ref,tol=5e-7))
            else: bad.append(f'{name}: no reopened file')
        if es:
            parts=[]; i=1
            while os.path.exists(f'{F}/{es.lower().ljust(5,"0")}{i:03d}.3de'): parts.append(dcread.read(f'{F}/{es.lower().ljust(5,"0")}{i:03d}.3de')[1]); i+=1
            setf=f'{F}/{es.lower().ljust(5,"0")}set.3de'; cent=dcread.read(setf)[1]; count+=len(parts)+1
            if len(parts)!=len(cent): bad.append(f'{name}: {len(parts)} element files, {len(cent)} centres')
            if exp is not None:
                if len(parts)!=len(exp): bad.append(f'{name}: {len(parts)} elements, not {len(exp)}')
                for k,(p,e) in enumerate(zip(parts,exp)): chk(f'3de {k+1}',same(p,e,tol=tol,ordered=name!='gridhol'))
            r=f'{F}/reopened/{name}-set.asc'
            if os.path.exists(r): chk('set reopened',same(dcread.read(r)[1],[(c[:3],c[3:],tuple(a)) for p in parts for c,a in p],tol=5e-7))
        if os.path.exists(f+'.dxf'):
            count+=1; L=dxf(f+'.dxf')
            # plotted flat, from the front: x = 960 + 240 x, y = 960 - 240 y, in whole numbers
            thick=any(a[1]>1 for p,q,a in ref); off_sheet=any(not(0<=960+240*v[0]<=1920 and abs(240*v[1])<=960) for p,q,a in ref for v in(p,q))
            if thick or off_sheet: notes.append(f'{name} dxf: {len(L)} lines for {len(ref)}'+(' (thick: many strokes)' if thick else ' (cut at the sheet edge)'))
            elif len(L)!=len(ref): bad.append(f'{name} dxf: {len(L)} lines for {len(ref)} in the drawing')
            else:
                off=max([abs(u-v) for (g,_),(p,q,a) in zip(L,ref) for u,v in zip(g,(960+240*p[0],960-240*p[1],960+240*q[0],960-240*q[1]))] or [0])
                if off>1.01: bad.append(f'{name} dxf: off by up to {off:.1f} units')
    print(f'{count} files read'); print('\n'.join(bad) or 'all agree'); print('Expected differences:',*notes,sep='\n ')
if __name__=="__main__": main()
