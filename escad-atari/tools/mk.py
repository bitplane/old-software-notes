"""mk.py SPEC.py NAME... : for each NAME in SPEC.D: DELE-ALL, run its batch, extra drive steps, save as NAME.MOD, check the file."""
import sys,os,time,glob,runpy
W=os.environ['ESCAD_WORK']; sys.path.insert(0,W+'/tools')
import drive
M=W+'/c/ESCAD/ESCAD.MOD'; B=W+'/c/ESCAD/ESCAD.BAT'
def do(*c):
    for x in c: drive.do(x)
fresh=[False]
def restart():
    fresh[0]=True
    import subprocess
    subprocess.run(["bash",W+"/tools/stop.sh"],stdout=subprocess.DEVNULL)
    subprocess.run(["bash",W+"/tools/start.sh"],stdout=subprocess.DEVNULL)
    import subprocess
    def dark():
        do('s:splash,470,180,260,130')
        return float(subprocess.run(['convert',W+'/run/shots/splash.png','-format','%[fx:mean]','info:'],capture_output=True,text=True).stdout or 1)
    do('w:12')
    for i in range(60):
        v=dark()
        if 0.5<v<0.97: break
        do('w:2')
    do('w:3','home','c:480,280','w:16')
def cmd(t,w=2): do('k:;','w:1.0','t:'+t,'k:Return',f'w:{w}')
def clear():
    cmd('dele-all',2); do('c:282,233','w:2')
def batch(name,lines,w=9,after=()):
    open(f'{B}/T.BAT','wb').write(('escad-batch\r\n'+''.join(l+'\r\n' for l in lines)+'~\r\n').encode('cp437'))
    open(f'{W}/batches/{name}.BAT','wb').write(open(f'{B}/T.BAT','rb').read())
    cmd('\\t',w)
def save(name):
    p=f'{M}/{name}.MOD'
    if os.path.exists(p): os.replace(p, f"{W}/old/{name}.{time.time():.0f}")
    for i in range(3):
        cmd('sadb',2.5); do('k:Escape','t:'+name,'k:Return','w:3')
        if os.path.exists(p): return True
        do(f's:fail_{name}_{i}','w:8','k:Return','w:3')
    return False
if __name__=='__main__':
    os.makedirs(W+'/batches',exist_ok=True)
    if os.environ.get('FRESH') or sys.argv[2]=='-r': restart(); del sys.argv[2]
    spec=runpy.run_path(sys.argv[1],init_globals=dict(do=do,cmd=cmd))['D']
    for n in sys.argv[2:]:
      for attempt in range(2):
        s=spec[n]; t0=time.time()
        if (s.get('fresh') or (attempt and True)) and not fresh[0]: restart()
        if not s.get('keep') and not fresh[0]: clear()
        fresh[0]=False
        batch(n,s['b'],s.get('w',9)); do('w:3')
        if 'x' in s: s['x']()
        do('w:6','m:620,390',f's:mk_{n}')
        ok=save(n)
        rows=open(f'{M}/{n}.MOD','rb').read().decode('cp437').split('\r\n') if ok else []
        if not ok: restart()
        print(n,'OK' if ok else 'FAILED',round(time.time()-t0),'s |',rows[2] if ok else '','|',len(rows)-5,'el |',' ; '.join(rows[4:-1][:4]),flush=True)
        if ok: break
