import sys,os,subprocess
from make import *
os.makedirs(H+"pics",exist_ok=True)
for n in sys.argv[1:]:
    if os.path.exists(H+"pics/%s.png"%n): continue
    reopen([n])
    if os.path.exists(H+"shots/ref_%s.png"%n):
        subprocess.run(["convert",H+"shots/ref_%s.png"%n,"-crop","632x512+105+114","+repage","+dither","-colors","16","PNG8:"+H+"pics/%s.png"%n])
