"""Try the layout on many projects: python3 -I check.py FILE... One line for each file, then totals.
places+4: do the four places after the table count, and is u32@32 the byte sum of table and extra places
storeys: does every place of section 4 have the right sum and does the storey name sit at 424; walls: do head, walls and sides end exactly where the storey ends"""
import sys, struct, collections
sys.path.insert(0, sys.argv[0].rsplit('/',1)[0]); from acp import rd
U=lambda b,o,n=1: struct.unpack_from('<%dI'%n,b,o)
tot=collections.Counter()
for p in sys.argv[1:]:
    b=rd(p); n=U(b,28)[0]; want=U(b,32)[0]; name=p.rsplit('/',1)[1][:22]
    x=4 if sum(b[36:36+16*(n+4)])==want else None
    N=n+(x if x is not None else 0); ent=[struct.unpack_from('<HHIII',b,36+16*i) for i in range(N)]
    good=all(sum(b[o:o+l])&0xffffffff==s for a,k,o,l,s in ent if o)
    st=ok=wl=wok=0; sizes=collections.Counter(); why=''
    for a,k,o,l,s in ent:
        if k!=4 or not o: continue
        m=U(b,o)[0]
        if l!=4+16*m and l!=8+16*m-4 and l<8+16*m-4: why='sec4 len %d for %d'%(l,m)
        for j in range(m):
            if o+8+16*j+12>o+l: break
            f,L,q=U(b,o+8+16*j,3); st+=1
            if f+L<=len(b) and sum(b[f:f+L])&0xffffffff==q: ok+=1
            else: continue
            R=U(b,f)[0]; sizes['storey %d'%R]+=1
            if R>=L or R<400: why='rec %d'%R; continue
            h=U(b,f+R,3); H=h[0]; virt=U(b,f+R+16)[0] if H>=20 else 0; cnt=h[2]; q2=f+R+H; end=f+L-virt; sizes['head %d'%H]+=1
            while q2+4<=end:
                r=U(b,q2)[0]
                if r<8 or q2+r>end: break
                sizes[r]+=1; q2+=r
            wl+=1
            if q2==end: wok+=1
            else: why+=' left %d of %d, next %d'%(end-q2,L,U(b,q2)[0] if q2+4<=len(b) else -1)
    tot['files']+=1; tot['sum rule, extra %s'%x]+=1; tot['all sums ok' if good else 'bad sums']+=1; tot['storeys']+=st; tot['storey sums ok']+=ok; tot['wall runs']+=wl; tot['wall runs to the end']+=wok
    print('%-22s u18 %d places %3d extra %s sums %s storeys %d/%d walls %d/%d %s %s'%(name,struct.unpack_from('<H',b,18)[0],n,x,good,ok,st,wok,wl,dict(sizes.most_common(6)),why))
print(dict(tot))
