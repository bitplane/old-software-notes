"""reopen.py NAME... : restart ESCAD once, then for each NAME: clear, load the frame drawing, add NAME.MOD with
HINZULADEN (LODB-PLUS), picture, save everything as ZZCHK.MOD and compare its elements with NAME.MOD's.
NAME=LARGE is loaded with LADEN alone (it is far outside the frame)."""
import sys,os,time,subprocess
W=os.environ['ESCAD_WORK']; sys.path.insert(0,W+'/tools')
exec(open(W+'/mk.py').read().split("if __name__=='__main__':")[0])
def rows(n): return [r for r in open(f'{M}/{n}.MOD','rb').read().decode('cp437').split('\r\n')[4:] if r]
def frame():
    b=['escad-batch','SETA-STY-01','SETA-LINECO-01','_xy,-50,-65','_xy,100,75','POIN','~']
    batch('FRAME',b[1:-1]); do('w:6'); assert save('FRAME'),'no frame'
def load(cmdname,n,w):
    cmd(cmdname,3); do('k:Escape','t:'+n+'.MOD','k:Return',f'w:{w}')
def one(n):
    if not os.path.exists(f"{M}/{n}.MOD"): return True, []
    alone = n=='LARGE'
    if alone: load('lodb',n,9)
    else:
        load('lodb','FRAME',6); load('lodb-plus',n,8)
    if n=='CIRCBIG': cmd('zomf',6)
    do('m:620,390','w:3',f's:re_{n}')
    ok=save('ZZCHK')
    got=rows('ZZCHK') if ok else []
    want=rows(n)
    if not alone: got=got[2:]
    norm=lambda l:[','.join(r.split(',')[:10]+r.split(',')[11:]) if r.split(',')[1] in ('9','29') else r for r in l]
    return ok and norm(got)==norm(want), got
def up():
    restart(); frame()
if __name__=='__main__':
    os.makedirs(W+'/old',exist_ok=True)
    up(); first=True
    for n in sys.argv[1:]:
        for att in range(3):
            if not first: clear()
            first=False
            good,got=one(n)
            print(n,'SAME' if good else 'DIFF', '' if good else got[:4],flush=True)
            if good: break
            up(); first=True
        if n.startswith(('MASK','HOT')): up(); first=True
