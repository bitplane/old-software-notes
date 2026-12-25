#!/usr/bin/env python3
# mtdump.py FILE [-h] - lists an MTcad .dra or .par file. -h: header only
import sys,struct
KIND='text copy link textlink bitmap'.split()
def bits(b): return [i for i in range(256) if b[i>>3]>>(i&7)&1]
def rng(l):
    o=[];
    for i in l:
        if o and o[-1][1]==i-1: o[-1][1]=i
        else: o.append([i,i])
    return ','.join(f'{a}' if a==b else f'{a}-{b}' for a,b in o) or 'none'
def z(b): return b.split(b'\0')[0].decode('cp932','replace')
def head(d):
    r=dict(ver=d[0],flag=d[1],comment=z(d[2:42]),color=d[42],style=d[43],layer=d[44],group=struct.unpack_from('<H',d,45)[0])
    r.update(shown=rng(bits(d[47:79])),locked=rng(bits(d[79:111])),snap=rng(bits(d[111:143])),view=struct.unpack_from('<4i',d,143),scale=struct.unpack_from('<i',d,159)[0],unit=d[163],prec=d[164],size=hex(d[165]))
    r['dim']=list(d[166:173])+list(struct.unpack_from('<2i',d,173))
    r['overlays']=[(z(d[o:o+19]),d[o+19],d[o+20],*struct.unpack_from('<2i',d,o+21)) for o in range(181,413,29) if d[o]]
    r['rest']=[(i,d[i]) for i in range(413,1024) if d[i]][:20]
    return r
def recs(d):
    o=1024+(4998 if d[1]&2 else 0)+(6528 if d[1]&1 else 0); assert (len(d)-o)%27==0,(len(d)-o)
    return [d[i:i+27] for i in range(o,len(d),27)]
def main(f,honly=0):
    d=open(f,'rb').read()
    for k,v in head(d).items(): print(f'  {k}: {v}')
    if d[1]&1:
        o=1024+(4998 if d[1]&2 else 0); L=d[o:o+6528]
        print('  layer names:',{i:z(L[i*19:i*19+19]) for i in range(256) if L[i*19]}); print('  gtab',L[4864:4896].hex()); 
        for g in range(32):
            b=L[4896+32*g:4928+32*g]
            if any(b) or L[5920+19*g]: print('  layer group',g,rng(bits(b)),z(L[5920+19*g:5939+19*g]))
    if honly: return
    R=recs(d); i=0
    while i<len(R):
        r=R[i]; a=struct.unpack_from('<5i',r,1); c,s,l,g,dl=struct.unpack_from('<BBBHB',r,21); att=f'c{c} s{s} l{l} g{g}'+(' DEL' if dl else '')
        if r[0]==0: print(i,'line',a[:4],('pad',a[4]) if a[4] else '',att)
        elif r[0]==1: print(i,'circ',a[:3],a[3]/1e6,a[4]/1e6,att)
        elif r[0]==2:
            q=R[i+1]; sp,n,j,fo,k,ew,eh,ln=struct.unpack_from('<iHBBBiiH',q,1); s2=''
            print(i,KIND[k] if k<5 else k,'xy',a[:2],'wh',a[2:4],'ang',a[4]/1e6,'space',sp,'n',n,'just',j&15,'vert',j>>4,'font',fo,'ew,eh',(ew,eh),'lines',ln,att,'| rec2 tail',q[20:].hex())
            j0=i+2
            if k==1: q=R[j0]; print('    copy group,first,dx,dy',struct.unpack_from('<Hiii',q,1),'tail',q[15:].hex()); 
            else:
                while j0<len(R) and R[j0][0]==3 and k in(3,) and j0==i+2: q=R[j0]; print('    lsp,llen,tab',struct.unpack_from('<ihb',q,1)); j0+=1; break
                t=[]; j1=j0
                while j1<len(R) and R[j1][0]==3: t+=struct.unpack_from('<13H',R[j1],1); j1+=1
                b=b''.join(bytes([v>>8,v&255]) if v>255 else bytes([v]) for v in t[:n]); print('    ',repr(b.decode('cp932','replace')),b.hex() if any(v>255 for v in t[:n]) else '','left over',[v for v in t[n:] if v][:6], 'codes' if j1-j0!=(n+12)//13 else '',j1-j0)
            while i+1<len(R) and R[i+1][0]==3: i+=1
        else: print(i,'kind',r[0],r.hex())
        i+=1
if __name__=='__main__': main(sys.argv[1],'-h' in sys.argv)
