# adfs.py IMAGE OUTDIR: unpack an old-map ADFS "D" floppy, names as name,type
import sys,os,struct
d=open(sys.argv[1],'rb').read()
if d[0x401:0x405] not in (b'Hugo',b'Nick'): sys.exit('not D format: %r %r'%(d[0x400:0x410],d[0x800:0x810]))
def walk(a,out,depth=0):
    os.makedirs(out,exist_ok=True)
    for i in range(77):
        e=d[a+5+26*i:a+31+26*i]
        if e[0]==0: break
        n=''.join(chr(c&127) for c in e[:10]).split('\r')[0].split('\0')[0]
        load,ex,ln=struct.unpack('<III',e[10:22]); s=int.from_bytes(e[22:25],'little')*256; at=e[25]
        if at&8: print('  '*depth+n+'/'); walk(s,out+'/'+n,depth+1)
        else:
            t=(load>>8)&0xfff if load>>20==0xfff else None
            nm=n.replace('/','.')+(',%03x'%t if t is not None else ',%x-%x'%(load,ex))
            open(out+'/'+nm,'wb').write(d[s:s+ln]); print('  '*depth+nm,ln)
walk(0x400,sys.argv[2])
