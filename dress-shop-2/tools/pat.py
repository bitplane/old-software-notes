# lists screen texts (STAT), inputs (GETS) and warning conditions from the script file PATTERNS. Run from C/DRESS2.
import re,sys
b=open(sys.argv[1],'rb').read().decode('cp437')
names={}
for m in re.finditer(r'([A-Z][A-Z0-9_]{1,7}) {0,6}(?<=.{8})\d{4}(?=[A-Z]{4})',b): pass
out=[]
for m in re.finditer(r'STAT(\d\d)(\d\d)(\d\d)|GETS(\d\d)(\d\d)(\d\d)',b):
    g=m.groups()
    if g[0]: out.append((m.start(),'T',g[0],g[1],b[m.end():m.end()+int(g[2])]))
    else: out.append((m.start(),'G',g[3],g[4],b[m.end():m.end()+int(g[5])]))
for o in out: print(o[0],o[1],o[2],o[3],o[4].rstrip())
