# gen.py OUT NAME... : writes a cmd.py file that makes the named drawings from drawings.txt
import sys,os
W=os.path.dirname(os.path.abspath(__file__))
D={}; n=None
for l in open(W+'/drawings.txt').read().split('\n'):
    if l.startswith('== '): n=l[3:].strip(); D[n]=[]
    elif n and l.strip(): D[n].append(l)
out=[]
for n in (sys.argv[2:] or D):
    c=D[n]; sheet='define sheet iso a4'
    if c and c[0].startswith('define sheet'): sheet,c=c[0],c[1:]
    out+=['close drawing quit',sheet]+c+['save drawing name Results:'+n,'!sleep 1','!shot s_'+n]
open(sys.argv[1],'w').write('\n'.join(out)+'\n')
