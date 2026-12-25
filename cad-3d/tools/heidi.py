"""heidi.py IMAGE OUTDIR - splits a double-sided image in START's 'Heidi' layout into its two single-sided halves and unpacks the files of each."""
import sys,os,struct
d=open(sys.argv[1],'rb').read(); out=sys.argv[2]; S=512; N=9
for side in (0,1):
    t=b''.join(d[(tr*2+side)*N*S:(tr*2+side+1)*N*S] for tr in range(80))
    print('side',side,t[:32].hex())
    b=t if t[11:13]==b'\0\2' else None
    spc,res,nf,root,tot,_,spf=2,1,2,112,720,0,5
    if b: spc=t[13]; res,=struct.unpack('<H',t[14:16]); nf=t[16]; root,=struct.unpack('<H',t[17:19]); spf,=struct.unpack('<H',t[22:24])
    ro=(res+nf*spf)*S; da=ro+root*32; fat=t[res*S:(res+spf)*S]
    def nxt(c): v=struct.unpack('<H',fat[c*3//2:c*3//2+2])[0]; return v>>4 if c&1 else v&4095
    def chain(c):
        o=b''; k=0
        while 2<=c<0xff0 and k<720: o+=t[da+(c-2)*spc*S:da+(c-1)*spc*S]; c=nxt(c); k+=1
        return o
    def walk(dr,path):
        for i in range(0,len(dr),32):
            e=dr[i:i+32]
            if not e[0]: break
            if e[0] in(0xe5,0x2e) or e[11]&8: continue
            n=e[:8].decode('latin1').strip()+('.'+e[8:11].decode('latin1').strip() if e[8:11].strip() else ''); n=n.replace('/','_')
            c,sz=struct.unpack('<HI',e[26:32]); tm,dt=struct.unpack('<HH',e[22:26])
            print(path+n,sz,f'{1980+(dt>>9)}-{dt>>5&15:02}-{dt&31:02}')
            if e[11]&16: walk(chain(c),path+n+'_')
            else: os.makedirs(f'{out}/{side}',exist_ok=True); open(f'{out}/{side}/{path+n}','wb').write(chain(c)[:sz])
    walk(t[ro:da],'')
