import subprocess,os,sys
W=os.path.dirname(os.path.abspath(__file__))
def act(*a):
    r=subprocess.run([W+'/x',*a],capture_output=True,text=True,timeout=115)
    if r.returncode or r.stderr.strip(): sys.exit('x failed: '+r.stderr[:500])
def fld(x,y,v): return ['c %d %d'%(x,y),'k End','k shift+Home','t %s'%v]
def add(*pts):
    a=[]
    for p in pts:
        a+=fld(725,159,p[0])+fld(725,187,p[1])+fld(725,215,p[2])+['c 726 244','w 0.2']
    return a
EXT=['mqo','suf','dxf','cob','x','sce','rds','pov']
D=W+'/wp/drive_c/d'
def saveas(name,n=0,shot=None):
    a=['c 14 36','c 37 107','w 0.7','c 608 412','w 0.2','k Home']+['k Down']*n+['k Return','w 0.2','c 510 382','k End','k shift+Home',r"t C:\d\%s"%name,'k Return','w 0.7']
    if n: a[-1]='w 1.8'; a+=['k Return','w 1.5']
    act(*a)
def sv(name):
    p=D+'/'+name+'.mqo'
    if os.path.exists(p): os.remove(p)
    saveas(name); 
    if not os.path.exists(p): act('s err'); sys.exit('not saved '+name)
def new(): act('k ctrl+n','w 0.8','k n','w 0.8')
def op(path):
    if not os.path.exists(W+'/wp/drive_c/'+path[3:].replace(chr(92),'/')): sys.exit('no '+path)
    new()
    act('k ctrl+o','w 0.7','k End','k shift+Home','t %s'%path,'w 0.3','k Return','w 1.5')
