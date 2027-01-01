"""dxall.py NAME... : convert c/ESCAD/ESCAD.MOD/NAME.MOD to c/ESCAD/DXF/NAME.DXF with DXF2MOD.PRG, restarting it
every 20 files (it crashed with a bus error after about 30 conversions in one run)."""
import sys,os,time,shutil,subprocess
W=os.environ['ESCAD_WORK']; sys.path.insert(0,W+'/tools')
import drive
def do(*c):
    for x in c: drive.do(x)
def up():
    for a in (['bash',W+'/tools/stop.sh'],['bash',W+'/tools/start.sh','dxf']): subprocess.run(a,stdout=subprocess.DEVNULL)
    do('w:30','home')
k=20
for n in sys.argv[1:]:
    p=f'{W}/c/ESCAD/DXF/{n}.DXF'
    if os.path.exists(p) or not os.path.exists(f'{W}/c/ESCAD/ESCAD.MOD/{n}.MOD'): continue
    shutil.copyfile(f'{W}/c/ESCAD/ESCAD.MOD/{n}.MOD',f'{W}/c/ESCAD/DXF/{n}.MOD')
    for a in range(2):
        if k>=20: up(); k=0
        do('c:250,224','w:1.5','k:Escape','t:'+n+'.MOD','k:Return','w:1.5','c:387,305','w:4')
        k+=1
        for i in range(60):   # a long drawing takes a while: wait for the end of the file
            if os.path.exists(p) and b'EOF' in open(p,'rb').read()[-12:]: break
            if not os.path.exists(p) and i>2: break
            time.sleep(3)
        if os.path.exists(p): break
        k=20
    print(n,os.path.exists(p),flush=True)
subprocess.run(['bash',W+'/tools/stop.sh'],stdout=subprocess.DEVNULL)
