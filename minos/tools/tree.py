"""tree.py FILE [ENTRY] [MAXDEPTH] - show the tree of an .IDS or .CLB as raw entries, and which bytes nothing points to"""
import sys,struct
from collections import Counter
f=sys.argv[1]; only=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None; maxd=int(sys.argv[3]) if len(sys.argv)>3 else 99
d=open(f,'rb').read(); n,=struct.unpack_from('<I',d,4)
kinds=Counter()
def walk(base,size,e,dep,seen):
    if (e[3]&0xffff)*24>size: print('  '*dep+'OUT OF RANGE',[hex(x) for x in e]); return
    a,b,c,i,t=e; hi=i>>16; i&=0xffff; cnt=t&255; kind=t>>8&255; mid=t>>16&255; lev=(t>>24)&127; p=base+24*i
    kinds[(lev,kind,mid)]+=1
    show=dep<=maxd
    if hi and lev&16: seen.append((hi>>2,1))
    if show: print('  '*dep+(f'hi={hi:x} '+d[base+6*hi:base+6*hi+24].hex(' ',4)[:20]+' ' if hi else '')+f'{a:08x} {b:08x} {c:08x} @{i} n={cnt} kind={kind:02x} mid={mid:02x} dim={lev}{"" if t>>31 else " NOHIGH"}',end='')
    if mid&0x30==0x30:
        seen.append((i,(cnt*8+23)//24))
        if show: print('  2d',[tuple(round(x,3) for x in struct.unpack_from('<2f',d,p+8*k)) for k in range(cnt)])
        return
    if not mid&0x10:
        if mid&0x20:
            seen.append((i,(cnt+23)//24)); 
            if show: print('  bytes',d[p:p+min(cnt,200)].hex(' ',4) if mid&2 else [round(x,5) for x in struct.unpack_from(f'<{cnt//8}d',d,p)])
        else:
            seen.append((i,cnt))
            if show: print('  pts',[tuple(round(x,4) for x in struct.unpack_from('<3d',d,p+24*k)) for k in range(min(cnt,64))])
        return
    if show: print()
    seen.append((i,(cnt*20+23)//24))
    for k in range(cnt): walk(base,size,struct.unpack_from('<5I',d,p+20*k),dep+1,seen)
for k in range(n):
    e=d[72+112*k:184+112*k]; name=e[:20].split(b'\0')[0]; w=struct.unpack_from('<28I',e)
    print('ENTRY',k,name,e[:20].hex(),'date',w[5:8],'off',hex(w[8]),'len',hex(w[9]),'units',w[10],'root',hex(w[11]),'dbl',struct.unpack_from('<2d',e,48),[hex(x) for x in w[16:]])
    if only and name.decode('latin1')!=only: continue
    seen=[]; walk(w[8],w[9],(0,0,0,w[10],w[11]),1,seen)
    cover=Counter()
    for i,m in seen:
        for j in range(i,i+m): cover[j]+=1
    tot=w[9]/24; miss=[j for j in range(int(tot)) if not cover[j]]; print('  units',tot,'missing',miss[:40],len(miss),'shared',sum(v>1 for v in cover.values()))
print(sorted((f'lev{l} kind{k:02x} mid{m:02x}',c) for (l,k,m),c in kinds.items()))
