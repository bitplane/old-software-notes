import sys
d=open(sys.argv[1],'rb').read(); i=10; hdr=None; files={}
while i<len(d):
    t=d[i]; i+=1
    if t==0x20: i+=2; continue
    assert t==0x11, hex(t)
    ln=int.from_bytes(d[i+15:i+18],'little'); b=d[i+18:i+18+ln]; i+=18+ln
    body=b''; p=1
    while p+258<=len(b): body+=b[p:p+256]; p+=258
    if b[0]==0x2c:
        hdr=body; name=body[:16].rstrip(b'\0').decode('latin1')
        print(name,'block',body[16],'type',body[18],'len',int.from_bytes(body[19:21],'little'),'loc',hex(int.from_bytes(body[21:23],'little')),'total',int.from_bytes(body[24:26],'little'))
    else:
        files.setdefault(name,b''); files[name]+=body[:int.from_bytes(hdr[19:21],'little')]
for n,v in files.items(): open(sys.argv[2]+'/'+n,'wb').write(v); print(n,len(v))
