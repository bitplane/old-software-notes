import sys, zlib, re, os
d=open(sys.argv[1],'rb').read(); out=sys.argv[2]
for m in re.finditer(rb'PK\x03\x04', d):
    o=m.start(); meth=int.from_bytes(d[o+8:o+10],'little'); cs=int.from_bytes(d[o+18:o+22],'little')
    n=int.from_bytes(d[o+26:o+28],'little'); e=int.from_bytes(d[o+28:o+30],'little')
    name=d[o+30:o+30+n]
    if not re.fullmatch(rb'[A-Za-z0-9_.\-]{1,20}', name): continue
    body=d[o+30+n+e:o+30+n+e+cs]
    try: data=zlib.decompress(body,-15) if meth==8 else body
    except Exception as ex: print('fail',name,ex); continue
    with open(os.path.join(out,name.decode()),'wb') as f: f.write(data)
    print(name.decode(), len(data))
