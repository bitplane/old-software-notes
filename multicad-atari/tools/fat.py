import sys,struct,os
d=open(sys.argv[1],'rb').read(); out=sys.argv[2]
bps,spc,res,nf,nr,ts=struct.unpack('<HBHBHH',d[11:21]); spf=struct.unpack('<H',d[22:24])[0]
res=res or 1
root=(res+nf*spf)*bps; data=root+nr*32; fat=d[res*bps:(res+spf)*bps]
def nxt(c):
    v=struct.unpack('<H',fat[c*3//2:c*3//2+2])[0]; return v>>4 if c&1 else v&0xfff
def chain(c):
    b=b''; seen=set()
    while 2<=c<0xff0 and c not in seen:
        seen.add(c); o=data+(c-2)*spc*bps; b+=d[o:o+spc*bps]; c=nxt(c)
    return b
def walk(b,path):
    for i in range(0,len(b),32):
        e=b[i:i+32]
        if not e or e[0]==0: break
        if e[0]==0xe5 or e[11]&8 or e[0]==0x2e: continue
        n=e[:8].decode('latin1').rstrip(); x=e[8:11].decode('latin1').rstrip()
        n=n+('.'+x if x else '')
        if '/' in n or n in('..','.'): continue
        c=struct.unpack('<H',e[26:28])[0]; s=struct.unpack('<I',e[28:32])[0]
        t,dt=struct.unpack('<HH',e[22:26])
        p=os.path.join(path,n)
        if e[11]&16:
            os.makedirs(p,exist_ok=True); walk(chain(c),p)
        else:
            open(p,'wb').write(chain(c)[:s]); print(s,f'{1980+(dt>>9)}-{(dt>>5)&15:02}-{dt&31:02}',p[len(out)+1:])
os.makedirs(out,exist_ok=True); walk(d[root:data],out)
