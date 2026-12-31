# build.py : (inside the box) put the finished set together in fine/ and write its README
import os,subprocess,sys,struct,re
sys.path.insert(0,"rd"); from desc import D; import read_vcad as R
from PIL import Image
OUT=sys.argv[1]; P=OUT+"/pictures"; os.makedirs(P,exist_ok=True)
reop=set(open("i3/done.txt").read().split()); miss=[]; rows=[]; nx={}
for n in D:
    mb=open("fin2/"+n,"rb").read(); size,=struct.unpack(">I",mb[83:87]); lib=n=="library"
    ext="vcadlib" if lib else "vcad"
    h=bytearray(mb); h[1:65]=bytes([len(n)])+n.encode().ljust(63,b"\0")          # the name inside the wrapper follows a renamed file
    import binascii; h[124:126]=struct.pack(">H",binascii.crc_hqx(bytes(h[:124]),0))
    open(f"{OUT}/{n}.{ext}.macbin","wb").write(h); open(f"{OUT}/{n}.{ext}","wb").write(mb[128:128+size])
    got=[]
    for e,to in (("dxf","dxf"),("igs","igs"),("txt","versalink.txt"),("pict","pict"),("hpgl","hpgl")):
        f=f"exp/{n}.{e}"
        if n+"."+e=="dim-linear-mark3.dxf": miss.append(n+"."+e)
        elif os.path.exists(f) and os.path.getsize(f)>0:
            open(f"{OUT}/{n}.{to}","wb").write(open(f,"rb").read()); got.append(e); nx[e]=nx.get(e,0)+1
        elif e!="hpgl" and not lib: miss.append(f"{n}.{e}")
    pic=""
    s=f"i3/shots/re_{n}.png"
    if n in reop and os.path.exists(s):
        im=Image.open(s).convert("RGB"); im=im.crop((0,0,640,480)).quantize(32,dither=0); im.save(f"{P}/{n}.png"); pic=f"[picture](pictures/{n}.png)"
    w,p,d=D[n]
    rows.append(f"| `{n}.{ext}` | {w} | {'`'+p+'`' if p else ''} | {d or ''} | {' '.join(got)} | {pic} | {'yes' if n in reop else ('used by the symbol drawings' if lib else '**no**')} |")
done=open("rd/head.md").read().replace("CHECKED",open("rd/checked.txt").read().strip())
open(OUT+"/README.md","w").write(done+"\n".join(rows)+"\n"+open("rd/tail.md").read())
print(len(D),"files",nx,"opened",len(reop&set(D)),"missing",miss)
