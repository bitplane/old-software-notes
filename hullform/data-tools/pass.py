from lib import *
import filecmp, shutil
C=D_+'/c/'
def hd(n): return open(C+'OURS/'+n+'.HUD','rb').read()
def off(n,sep=''):
    s.main(); s.say(1,'Write hull lines to file'); s.say(5,'Enter file name'); s.say(n+'.OFF'); time.sleep(.6)
    if 'separation' in '\n'.join(text()): s.say(sep); time.sleep(.6)
    s.main()
def pic(n):
    s.ortho(2,sec='y',butt=2,wl=3); s.still(.5,20); im=grab(); im.save(f'{D_}/pics/{n}.png'); SHOTS.append(im.resize((320,240))); s.key('space'); time.sleep(.4); s.main()
def plot(n):
    s.device(9,n+'.PLT'); s.ortho(2,sec='y',butt=2,wl=3); time.sleep(1.5); s.key('space'); time.sleep(.5); s.main(); s.device(4)
for n in os.environ['N'].split():
    t0=time.time()
    try:
        s.main()
        if 'Currently using hull' in '\n'.join(text()): s.say(2,'Delete current hull'); s.say(10,'sure'); s.say('y'); time.sleep(.6)
        if n=='EMPTY':
            s.main(); s.say(1,'Write hull lines to file'); s.say(1,'Enter file name'); s.say(n); time.sleep(.6); s.main()
            if 'no hull defined' not in '\n'.join(text()): raise Problem('not empty')
        else: s.load(n)
        r=s.save('CHK'); same=open(C+'OURS/CHK.HUD','rb').read()==hd(n)
        if n!='EMPTY': s.load(n); off(n); pic(n); plot(n)
        else: im=grab(); im.save(f'{D_}/pics/{n}.png')
        print('OK',n,'same' if same else 'DIFFERS',os.path.exists(C+n+'.OFF'),os.path.exists(C+n+'.PLT'),round(time.time()-t0),flush=True)
    except Problem as e:
        print('FAIL',n,str(e)[-300:],flush=True); shot('problem_'+n)
        for i in range(4): s.key('space'); time.sleep(.3)
        try: s.say('X')
        except Problem: pass
