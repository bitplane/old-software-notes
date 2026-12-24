"""pair.py ASC DIN - pairs the objects of the same drawings in an ASCII and a binary export and finds where each ASCII field is in the 180-byte record"""
import re,struct,sys,collections
KEEP=False
def ascii_drawings(p):
    D={};cur=None
    for l in open(p,'rb').read().decode('cp437').split('\r\n'):
        if l.startswith('DESI-III'): cur=None; continue
        f=[a if a is not None and q=='' else (a if q=='' else q) for a,q in []]
        f=[m.group(1).replace("''","'") if m.group(1) is not None else m.group(2) for m in re.finditer(r"'((?:[^']|'')*)'|([^\s,']+)",l)]
        if not f: continue
        if f[0]=='00': cur=f[2].rstrip()[:8]; D[cur]=dict(head=[f],ents=[])
        elif cur is None: continue
        elif f[0].startswith('-'): D[cur]['head'].append(f)
        elif f[0]=='99': D[cur]['ents'][-1]+=f[2:]
        else: D[cur]['ents'].append(f)
    return D
def binary_drawings(p,H=12):
    b=open(p,'rb').read(); R=[b[i:i+180] for i in range(0,len(b),180)]; D={}; k=0
    while k<len(R):
        if R[k][:12]==b'DESI-III-BIN' and k+1<len(R) and R[k+1][:12]!=b'DESI-III-BIN':
            h=b''.join(R[k+1:k+1+H]); n=h[10:30].decode('cp437')[:8].rstrip(); k+=1+H; e=[]
            while R[k][:12]!=b'DESI-III-BIN': e+=[R[k]]*(R[k][12:16]!=b"\0\0\0\0" or KEEP); k+=1
            D[n]=dict(head=h,ents=e)
        else: k+=1
    return D
if __name__=='__main__':
    A=ascii_drawings(sys.argv[1]); B=binary_drawings(sys.argv[2]); T=collections.defaultdict(list)
    for n in A:
        a,b=A[n]['ents'],[y for y in B[n]['ents'] if y[16]!=24]
        if len(a)!=len(b): print('different counts',n,len(a),len(b)); 
        if len(a)==len(b) or n==list(A)[-1]:
            for x,y in zip(a,b): T[int(x[0])].append((x,y))
    codes=collections.Counter((t,struct.unpack_from('<h',y,12)[0],struct.unpack_from('<h',y,16)[0]) for t in T for x,y in T[t]); print(sorted(codes.items()))
    for t in sorted(T):
        P=T[t]; print('==',t,P[0][0][1],len(P))
        nf=min(len(x) for x,_ in P)
        for i in range(2,nf):
            try: v=[float(x[i]) for x,_ in P]
            except ValueError:
                s=P[0][0][i]; print(i,'text',repr(s[:20]),{y.find(x[i].rstrip().encode('cp437')) for x,y in P if x[i].strip()}); continue
            dv=len(set(v)); tol=.0051 if any(abs(q*100%1)>1e-6 for q in v) else .051; hit=[]
            for o in range(0,180):
                for f in ('<f','<h','<b') if True else ():
                    if o+struct.calcsize(f)>180 or (f!="<b" and o%2): continue
                    ok=True
                    for q,(x,y) in zip(v,P):
                        g=struct.unpack_from(f,y,o)[0]
                        if not abs(g-q)<=(tol if f=='<f' else 0): ok=False; break
                    if ok: hit.append(f'{o}{f[1]}')
            if dv>1 or v[0]!=0: print(i,'distinct',dv,'e.g.',sorted(set(v))[:4],hit[:12])
            else: print(i,'always 0')
