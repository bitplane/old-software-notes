import os,sys
W=__file__.rsplit('/',2)[0]
names=sorted((f.split('#')[0] for f in os.listdir(f'{W}/out/{sys.argv[1]}') if f.endswith('#C5C004')), key=str.upper)
s=[]
for n in sys.argv[2:]:
    s+=['oa o','w 7']+['k Down Arrow']*names.index(n)+['w 1','k Return','w 18','m 20 215','w 2',f's re_{n}']
print('\n'.join(s))
