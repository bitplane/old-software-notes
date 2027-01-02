# pclraster.py IN.pcl OUT_PREFIX : PCL raster (ESC*b#M/#W, modes 0 and 2) to one PNG per page.
import sys,re,subprocess
d=open(sys.argv[1],'rb').read(); i=0; mode=0; rows=[]; pages=[]
def unpack(b):
    o=bytearray(); j=0
    while j<len(b):
        n=b[j]; j+=1
        if n<128: o+=b[j:j+n+1]; j+=n+1
        elif n>128: o+=b[j:j+1]*(257-n); j+=1
    return bytes(o)
while i<len(d):
    if d[i]==12: pages.append(rows); rows=[]; i+=1; continue
    m=re.match(rb'\x1b\*b(\d+)([MW])',d[i:i+12])
    if m:
        n=int(m[1]); i+=m.end()
        if m[2]==b'M': mode=n
        else: rows.append(unpack(d[i:i+n]) if mode==2 else d[i:i+n]); i+=n
        continue
    i+=1
if rows: pages.append(rows)
for k,r in enumerate(pages,1):
    w=max((len(x) for x in r),default=1) or 1
    open('%s-%d.pbm'%(sys.argv[2],k),'wb').write(b'P4\n%d %d\n'%(w*8,len(r))+b''.join(x.ljust(w,b'\0') for x in r))
    print(k,w*8,len(r))
