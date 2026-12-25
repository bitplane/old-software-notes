#!/usr/bin/env python3
"""exports.py NAME... - checks drawings/NAME,050 as the reader understands it against the program's own exports:
NAME-qrt (corners in place), NAME-bau (corners in place) and NAME-VIEW,aff (Draw, flat). Prints how many corners differ and by how much."""
import sys,os,re,glob,struct,importlib.util
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sp=importlib.util.spec_from_file_location('r',H+'/tools/3d-editor.py'); r=importlib.util.module_from_spec(sp); sp.loader.exec_module(r)
num=lambda t:[float(x) for x in t.split(',')]
def near(a,b): return max(abs(x-y) for x,y in zip(a,b))
def say(n,what,A,B):
    if len(A)!=len(B): print(f'{n:12} {what:9} {len(A)} corners in the scene, {len(B)} in the export'); return
    d=[near(a,b) for a,b in zip(A,B)]; print(f'{n:12} {what:9} {len(A):4} corners, {sum(x>0 for x in d):4} differ, by {max(d,default=0):g} at most')
for n in sys.argv[1:]:
    s=r.Scene(open(f'{H}/drawings/{n},050','rb').read()); F=list(s.flat())
    quad=[[p[i] for i in q] for e,c,p,Q in F for q in Q]
    for f in glob.glob(f'{H}/drawings/{n}-qrt'):
        t=open(f,encoding='latin1',newline='').read().replace('\r','\n'); B=[]; A=[]
        for k,l,a,b in re.findall(r'(TRIANGLE|PARALLELOGRAM)\s*\(\s*loc =\s*\(([^)]*)\)\s*v1 =\s*\(([^)]*)\)\s*v2 =\s*\(([^)]*)\)',t):
            l,a,b=num(l),num(a),num(b); B+=[tuple(l),tuple(x+y for x,y in zip(l,a)),tuple(x+y for x,y in zip(l,b))]
        say(n,'qrt',sorted(set(p for q in quad for p in q)),sorted(set(tuple(int(v) for v in p) for p in B)))
    for f in glob.glob(f'{H}/drawings/{n}-bau'):
        t=open(f,encoding='latin1',newline='').read().replace('\r','\n'); B=[]
        for blk in re.findall(r'point \{(.*?)\}',t,re.S): B+=[tuple(num(x)) for x in blk.split()]
        say(n,'bau',[p for e,c,p,Q in F if Q for p in p],B)
    for f in sorted(glob.glob(f'{H}/drawings/{n}-*,aff')):
        v=f[:-4].rsplit('-',1)[1]; b=open(f,'rb').read(); B=[]; p=40
        while p+8<=len(b):
            k,l=struct.unpack('<2i',b[p:p+8])
            q=p+40
            if l<8: break
            while q<p+l:
                t,=struct.unpack('<i',b[q:q+4]); q+=4
                if t&255 in(2,8): x,y=struct.unpack('<2i',b[q:q+8]); q+=8; B.append((t&255,x/100-640,y/100-512))
                elif t&255==0: break
            p+=l
        A=[]
        for e,c,pt,Q in F:
            for q in Q: A+=[(2 if j==0 else 8,)+tuple(r.project(v,s.viewer,pt[i])) for j,i in enumerate(q+(q[0],))]
        say(n,v+'.aff',A,B)
