# T.py: one start of AutoSketch per plotter; `mix` plotted to a file. First it only looks at the questions.
from sk import *
def start(answers, tag):
    c=W+'/rpc4/hostfs/Resources/SketchCfg'
    if os.path.exists(c): os.remove(c)
    subprocess.run(['bash',W+'/tools/boot2.sh'],stdout=subprocess.DEVNULL)
    for i,a in enumerate(answers): typed(str(a)); key('Return'); time.sleep(2.5); 
    subprocess.run(['import','-display',':2719','-window','root','-crop','800x620+0+0','+repage',W+'/shots/T_%s.png'%tag])
import shutil
os.makedirs(W+'/plotters',exist_ok=True)
for tag,a,y in (('dmp56',[5,11,4],323),('laserjet',[3,1,1,4],307),('fx80',[2,1,4],307)):
    start([1,3,1]+a,tag); time.sleep(5); shot('U0_'+tag)
    opn('mix',3); shot('U1_'+tag); m('file',14,1.5); named('mix_'+tag[:5]); time.sleep(1.5); shot('U2_'+tag); click(232,y,2)
    f=waitfile('PLT','mix_'+tag[:5],60)
    if f:
        time.sleep(45); shutil.copy(f,W+'/plotters/')
    shot('U3_'+tag); print(tag,f and os.path.getsize(f),flush=True)
sheet(['T_laserjet','U2_laserjet','U3_laserjet','U3_dmp56','U3_fx80'],tile='3x',geom='480x360')
print('DONE')
