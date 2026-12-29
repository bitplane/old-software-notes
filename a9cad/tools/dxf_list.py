#!/usr/bin/env python3
"""List the entities in an ASCII DXF (and the $ACADVER) as one line each. Usage: dxf_list.py FILE...  (DWG: prints the version magic.)"""
import sys
MAGIC={b'AC1009':'R11/12',b'AC1012':'R13',b'AC1014':'R14',b'AC1015':'2000',b'AC1018':'2004'}
SKIP={'5','330','100','102','360','67'}
def show(path):
    data=open(path,'rb').read()
    if data[:4]==b'AC10':
        print(path,'DWG',data[:6].decode(),MAGIC.get(data[:6],'?'),len(data)); return
    lines=data.decode('cp1252','replace').splitlines()
    pairs=[(lines[i].strip(),lines[i+1]) for i in range(0,len(lines)-1,2)]
    sec=None; ent=None; out=[]; ver=None
    for i,(c,v) in enumerate(pairs):
        if c=='9' and v=='$ACADVER': ver=pairs[i+1][1]
        if c=='2' and i and pairs[i-1]==('0','SECTION'): sec=v
        if c=='0':
            if ent: out.append(ent)
            ent=None
            if sec=='ENTITIES' and v not in ('ENDSEC','SECTION','EOF'): ent=[v]
            if v=='ENDSEC': sec=None
        elif ent is not None and c not in SKIP: ent.append(f'{c}={v.strip()}')
    print(path,'DXF',ver,MAGIC.get((ver or '').encode(),'?'),len(out),'entities')
    for e in out: print('  '+' '.join(e))
for p in sys.argv[1:]: show(p)
