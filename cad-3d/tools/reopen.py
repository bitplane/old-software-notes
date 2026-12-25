# reopen.py - opens each file, takes the screen, saves it again as R\ plus the same name; prints whether the bytes are equal
import os
C=D+'/c/CAD3D/'
idle(make=True); upd()
first=True
for n in FILES:
    a=n+'.3D'; load(a,empty=first); first=False
    shot('r-'+n.lower()); b='ZZ'+n[:6]+'.3D'
    if os.path.exists(C+b): print(n,'copy exists already'); continue
    saveall(b)
    same=os.path.exists(C+b) and open(C+a,'rb').read()==open(C+b,'rb').read()
    print(n,'same' if same else 'DIFFERENT',flush=True)
