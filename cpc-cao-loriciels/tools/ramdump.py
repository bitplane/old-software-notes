import sys,glob,re
# writes the 64K base RAM of the running cap32 (found through the firmware jumpblock at &BB00)
for p in glob.glob('/proc/[0-9]*'):
    try: c=open(p+'/cmdline','rb').read()
    except Exception: continue
    if not c.split(b'\0')[0].endswith(b'kit/cap32') or b'oc-try-cpc-cao-loriciels' not in c: continue
    for line in open(p+'/maps'):
        a,perm=line.split()[:2]; s,e=(int(x,16) for x in a.split('-'))
        if 'rw' not in perm or e-s>300_000_000: continue
        try:
            with open(p+'/mem','rb') as m: m.seek(s); d=m.read(e-s)
        except Exception: continue
        i=d.find(b'COMMANDE ?')
        if i<0: continue
        for mm in re.finditer(rb'(?:\xcf..){60}',d,re.S):
            base=mm.start()-0xBB00
            if 0<=base and base<i<base+0x10000:
                open(sys.argv[1],'wb').write(d[base:base+0x10000]); print('ok, COMMANDE at &%04X'%(i-base)); sys.exit()
    sys.exit('not found')
