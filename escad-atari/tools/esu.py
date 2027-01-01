"""ESU export (APT/name: writes the picked elements) of SQUARE, ARCS, MIXED; then the dialogs of DAT/SQUARE, with pictures."""
import sys,os,runpy
W=os.environ['ESCAD_WORK']; sys.path.insert(0,W)
exec(open(W+'/mk.py').read().split("if __name__=='__main__':")[0])
D=runpy.run_path('s3.py',init_globals=dict(do=do,cmd=cmd))['D']
def nop():
    for i in range(3): do('c:600,380,3','w:0.5')
def at(x,y): do(f'c:{round(317+6*x)},{round(176+6*y)}','w:1.5')
PICKS={'SQUARE':[(10,0),(20,10),(10,20),(0,10)],'TWO':[(10,7.5),(10,22.5)],'MIXED':[(10,0),(40,10),(25,15),(5,25),(5,35)]}
for i,(n,pk) in enumerate(PICKS.items()):
    restart(); batch(n,D[n]['b']); do('w:6')
    if n=='MIXED': do('t:TEST 1','k:Return','w:7')
    nop()
    for p in pk: at(*p)
    cmd('APT/'+n,8); do(f's:esu_{n}'); print(n,os.path.exists(W+f'/c/ESCAD/ESCAD.APT/{n}.ESU'),flush=True)
restart(); batch('SQUARE',D['SQUARE']['b']); do('w:6'); nop()
for p in PICKS['SQUARE']: at(*p)
cmd('DAT/SQUARE',5); do('s:dat1')
