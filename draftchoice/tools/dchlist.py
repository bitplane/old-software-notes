"""dchlist.py FILE [short] - lists the objects of a DraftChoice drawing, by the layout on the format page. Lengths come out in millimetres."""
import sys,struct
N={17:'line',18:'arrow',19:'circle/ellipse',20:'text',21:'box',22:'bezier',23:'arc',24:'polygon',25:'symbol use',28:'dimension',29:'picture',30:'polyline',31:'mark',33:'spline',34:'coordinate',35:'angle',38:'leader',40:'tape',41:'balloon',42:'radius/diameter'}
def real(b): return 0.0 if b[0]==0 else (-1 if b[5]&128 else 1)*(1+((int.from_bytes(b[1:6],'little')&(1<<39)-1)/(1<<39)))*2.0**(b[0]-129)
def main(f,short):
    d=open(f,'rb').read(); p=19 if d[:1]==b'\x12' else 0; print('starts',d[:19] if p else 'plain','version',struct.unpack_from('<H',d,p+2)[0]); p+=4; n=0; seen={}
    while p+4<=len(d):
        t,l=struct.unpack_from('<HH',d,p); p+=4
        if t==40: l+=6
        b=d[p:p+l]; p+=l; seen[t]=seen.get(t,0)+1
        if t==1: break
        if t==11:
            if b[1:13].strip()[-6:]!=b'-Layer' : print('  layer',seen[11],b[1:1+b[0]].decode('cp437'),'visible',b[13],'protected',b[14],'colour',b[15])
        if t==6: print('  symbol, bytes',l,b[:16])
        if t in N:
            n+=1; st,w,ft,fi=struct.unpack_from('<HBBB',b); la=struct.unpack_from('<H',b,6)[0]; q=b[14:]
            if t in(30,33): R=[real(q[0:6]),real(q[6:12]),'n',struct.unpack_from('<H',q,14)[0]]+[real(q[16+6*i:22+6*i]) for i in range((len(q)-16)//6)]
            elif t==20: R=[real(q[6*i:6*i+6]) for i in range(6)]+[q[36:]]
            elif t==29: R=[real(q[6*i:6*i+6]) for i in range(5)]
            elif t==40: R=[real(q[0:6]),real(q[6:12]),real(q[14:20])]+[real(q[22+6*i:28+6*i]) for i in range((len(q)-22)//6)]
            else: R=[real(q[6*i:6*i+6]) for i in range(len(q)//6)]
            wild=any(isinstance(v,float) and abs(v)>1e4 for v in R)
            if not short or wild: print(n,N[t],'layer',la,'style',st,'width',w,'type/font',ft,'fill',fi,'|',' '.join(f'{v:.5g}' if isinstance(v,float) else str(v) for v in R[:18]),'  <<< WILD' if wild else '')
    print({N.get(k,k):v for k,v in seen.items()},'end at',p,'of',len(d))
main(sys.argv[1],len(sys.argv)>2)
