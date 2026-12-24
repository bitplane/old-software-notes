#!/usr/bin/env python3
"""tsqdump.py FILE... - prints what is in T-Square drawings (.DRW) and symbols (.SEG)"""
import sys
KIND={1:'line',2:'circle',3:'part circle',4:'arc',5:'hatch',6:'symbol',7:'memory symbol',8:'text',9:'dimension',10:'node',12:'thick line?'}
def mbf(b):
    if b[3]==0: return 0.0
    v=((b[2]&127|128)<<16|b[1]<<8|b[0])/2**24*2.0**(b[3]-128); return -v if b[2]&128 else v
def show(v): return f'{v:.7g}'
def main(f):
    b=open(f,'rb').read(); H=[mbf(b[i:i+4]) for i in range(0,180,4)]; seg=f.lower().endswith('.seg')
    print('==',f,len(b)); print('head',' '.join(f'{i}:{show(v)}' for i,v in enumerate(H) if v))
    n=int(H[4] if seg else H[0]); r=10
    while r<n and 20*r<=len(b):
        p=20*(r-1); q=b[p:p+4]; k=(q[0]-1)//15; c=max(1,q[3])
        print(r,KIND.get(k,k),'level',(q[0]-1)%15+1,'pen',(q[1]-1)%15+1 if q[1] else 0,'type',(q[1]-1)//15 if q[1] else 0,'b2',q[2],'n',q[3])
        for j in range(c):
            x=b[p+20*j:p+20*j+20]; print('      ',x[:4].hex(),' '.join(show(mbf(x[4+4*i:8+4*i])) for i in range(4)) if len(x)==20 else 'short',(''.join(chr(z) if 32<=z<127 else '.' for z in x) if j else ''))
        i=0 if k==8 else 1 if k==9 and c==4 else None
        if i is not None:
            h=lambda x: mbf(bytes([x[0],x[1],x[2]&127,x[3]])); t0=p+20*i; n8=b[t0+2]; s=b[t0+44:t0+60]+b[t0+60:p+20*c]
            print('       text',repr(s[:n8].decode('cp437')),'font',(b[t0+1]-1)//15,'pen',(b[t0+1]-1)%15+1,'width',show(h(b[t0+20:t0+24])),'height',show(h(b[t0+40:t0+44])))
        r+=c
if __name__=='__main__':
    for f in sys.argv[1:]: main(f)
