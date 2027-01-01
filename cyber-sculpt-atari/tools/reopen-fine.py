# after a restart: load every file of testdata/fine and take its picture (ro_NAME)
import os,sys
from mk import *
names=sorted(f for f in os.listdir(H+'/c') if os.path.exists(sys.argv[1]+'/'+f))
top={'EXSEG3','EXLEN','EXTWCW','EXTWCCW','EXTURN','EXVTW','EXLINE','SPRING4','SPRING8','SPPART','SPNOCAP','PEXCONT','PEXFIXED','PEXSCALE','SPHBIG'}
def snap(n): shot('ro_'+n); print('opened',n,flush=True)
def d3(f):
    n=f[:-4]; new(); load(f); editor(); pick(0); b('top' if n in top else 'ft',3)
    if n.startswith('TRICOL'):
        b('fsel',1); selface(A,B,C); b('color',3); snap(n); d('c:372,353'); W(2.5); b('vsel',1)
    else: snap(n)
    b('exit',2.5)
only=sys.argv[2:]
models=[f for f in names if f.endswith('.3D2') and f!='EMPTY.3D2']
for f in models:
    if not only or f in only: d3(f)
new(); tool(75)
for f in [f for f in names if f.endswith('.TMP') and (not only or f in only)]:
    clear(); filedialog(0,f,'c:420,336'); W(2); snap(f.replace('.','_'))
d('c:448,353'); W(4)
d('c:143,233'); W(1); d('d:143,233'); W(3); d('c:431,89'); W(1.5)
for f in [f for f in names if f.endswith('.PTH') and (not only or f in only)]:
    d('c:559,169'); W(1.5); filedialog(0,f,'c:431,169'); W(2); snap(f.replace('.','_'))
d('c:495,361'); W(3); d('c:323,329'); W(3)
tool(91)
for f in [f for f in names if f.endswith('.CS1') and (not only or f in only)]:
    filedialog(0,f,'c:127,233'); W(3); snap(f.replace('.','_'))
d('c:375,313'); W(3)
if not only or 'EMPTY.3D2' in only:
    new(); load('EMPTY.3D2'); editor(); pick(0); snap('EMPTY'); b('exit',2.5)
print('ALL DONE',flush=True)
