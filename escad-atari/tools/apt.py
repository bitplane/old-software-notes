import sys,os
W=os.environ['ESCAD_WORK']; sys.path.insert(0,W)
exec(open(W+'/mk.py').read().split("if __name__=='__main__':")[0])
import runpy
D=runpy.run_path('s3.py',init_globals=dict(do=do,cmd=cmd))['D']
restart(); batch('SQUARE',D['SQUARE']['b']); do('w:6')
for i in range(3): do('c:600,380,3','w:0.5')
for x,y in ((10,0),(20,10),(10,20),(0,10)): do(f'c:{round(317+6*x)},{round(176+6*y)}','w:1.5')
cmd('DAT/SQUARE',5); do('c:360,224','w:4','s:dat2','k:Return','w:4','s:dat3','k:Return','w:4','s:dat4','k:Return','w:4','s:dat5','k:Return','w:8','s:dat6')
print('apt',os.path.exists(W+'/c/ESCAD/ESCAD.APT/SQUARE.APT'))
