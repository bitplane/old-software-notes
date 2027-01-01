# reopen.py DISKLETTER : steps that open every drawing on that disk (in the order of the Open list) and take a picture
import os,sys
W=__file__.rsplit('/',2)[0]
names=sorted((f.split('#')[0] for f in os.listdir(f'{W}/out/{sys.argv[1]}') if f.endswith('#C5C004')), key=str.upper)
s=[]
for i,n in enumerate(names):
    s+=['oa o','w 7']+['k Down Arrow']*i+['w 1','k Return','w 70' if n=='MANY64' else 'w 18','m 20 215','w 2',f's re_{n}']
print('\n'.join(s))
