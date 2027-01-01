# reopen.py : steps that open every drawing on the extracted work disk (in the order of the Open box) and take a picture
import os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out=W+'/out/disk'
dirs=5   # Arch.Data, Icons, Patterns, Pyoh.Data, Sample.Clipart come first in the Open box
names=sorted((f.split('#')[0] for f in os.listdir(out) if f.endswith('#C5C000')), key=str.upper)
s=[]
allnames=sorted(names+['ARCH.DATA','ICONS','PATTERNS','PYOH.DATA','SAMPLE.CLIPART'], key=str.upper)   # one list, files and folders
for i,n in enumerate(names):
    s+=['oa o','w %d'%(30 if i==0 else 7)]+['k Down Arrow']*allnames.index(n)+['w 1','k Return','w %d'%(60 if n=='MANY' else 24 if n=='HOUSE' else 16)]
    if n=='FAR': s+=['d 170 176 640 176','w 10','d 649 64 649 162','w 10']
    s+=['m 660 215','w 2',f's re_{n}']
print('\n'.join(s))
