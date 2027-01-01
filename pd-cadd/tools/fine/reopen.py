import sys,os,glob,subprocess as sp; sys.path.insert(0,os.path.dirname(__file__)); from jobs import *
F=os.environ['FINE']  # the testdata/fine folder
def namecrop(path,w):
    return sp.run(['convert',path,'-crop','%dx9+284+459'%w,'+repage','rgb:-'],capture_output=True).stdout
def pic(n):
    M(600,440,.5); grab(W+'/shots/R-%s.png'%n)
    sp.run(['convert',W+'/shots/R-%s.png'%n,'-strip','PNG8:%s/pictures/%s.png'%(F,n)])
names=sys.argv[1:]
for n in names:
    ext='DWG'
    if n.endswith('.BLK'):
        b=n[:-4]
        home(); cmd('dl',.8); T('BASEM',1); settle(); cmd('za',.5); settle()
        cmd('bl',1); T(b,1.2); cmd('bp',1); T(b,.8); C(*P(80,60),b=3,wait=1.2); K('Escape',.5); cmd('rg',.8); settle(); pic('BLK-'+b)
        print(n,'placed',flush=True); cmd('ed',.5); K('y',.8); continue
    home(); cmd('dl',.8); T(n,1); settle(); cmd('za',.5); settle(); cmd('rg',.6); settle()
    pic(n)
    saved=W+'/shots/%s.png'%n
    w=73+8*len(n)
    ok = os.path.exists(saved) and namecrop(saved,w)==namecrop(W+'/shots/R-%s.png'%n,w) and any(namecrop(W+'/shots/R-%s.png'%n,w+24)[(w+8)*3:(w+24)*3])
    print(n,'name-ok' if ok else 'NAME?',flush=True)
