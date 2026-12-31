"""python3 -B draw.py NAME...  : each drawing starts from the freshly loaded program (fresh.szx) and ends with VU-3D's own Save."""
import sys, math, time, re
from lib import *
import vu3d
R={}
def rec(f): R[f.__name__.rstrip('_')]=f; return f
def ngon(n,r=30,a0=90,cx=120,cy=72): return [(cx+round(r*math.cos(math.radians(a0+360*i/n))),cy+round(r*math.sin(math.radians(a0+360*i/n)))) for i in range(n)]
CUBE=(120,72,160,112)
def status(t=''): note('  ',t,dbar())
def box(z=20,top=False,r=CUBE):
    rect(*r); plane(z); close(top)
def prism(pts,z=20):
    poly(pts); status('z0'); plane(z); close()
@rec
def empty(): pass
@rec
def cube(): box()
@rec
def cubeopen(): box(top=True)
@rec
def cube40(): box(40)
@rec
def cube1(): box(1)
@rec
def tri(): prism([(120,102),(94,57),(146,57)])
@rec
def penta(): prism(ngon(5))
@rec
def hexa(): prism(ngon(6))
@rec
def gon16(): prism(ngon(16,40))
@rec
def ell(): prism([(100,52),(150,52),(150,72),(120,72),(120,102),(100,102)])
@rec
def star(): prism([p for o,i in zip(ngon(5,40),ngon(5,16,126)) for p in (o,i)])
@rec
def pyramid():
    rect(*CUBE); plane(20); key('r',10); status('top'); close()
@rec
def cone():
    poly(ngon(12,30)); plane(30); key('r',10); status('top'); close()
@rec
def flared():
    rect(*CUBE); plane(20); key('m',2); status('top'); close()
@rec
def ball():
    poly(ngon(8,12))
    for z,k,n in ((5,'m',3),(10,'m',2),(15,'m',1),(25,'r',1),(30,'r',2),(35,'r',3)):
        plane(z); key(k,n); status('z%d'%z)
    close()
def lean(x,y):
    rect(*CUBE); plane(20); shift_exact(x,y); status('moved'); close()
@rec
def leanx(): lean(160,centre0[1])
@rec
def leany(): lean(centre0[0],centre0[1]+20)
@rec
def leandl(): lean(centre0[0]-20,centre0[1]-20)
@rec
def uneven():
    rect(60,52,100,92); rect(140,52,180,92); status('two'); plane(10); close(); status('after close 1'); plane(30); close()
@rec
def three():
    for x in (40,100,160): rect(x,52,x+40,92)
    plane(20)
    for i in range(3): status('closing'); close()
@rec
def cup():
    rect(100,52,150,102); plane(4); rect(110,62,140,92); plane(30)
    status('c1'); close(True); status('c2'); close(True)
@rec
def nest3():
    rect(80,32,170,122); rect(95,47,155,107); rect(110,62,140,92); plane(20)
    for i in range(3): status('closing'); close()
@rec
def late():
    rect(70,52,110,92); plane(10); rect(130,52,170,92); plane(20)
    for i in range(2): status('closing'); close()
@rec
def big(): box(20,r=(0,0,240,144))
@rec
def corner(): prism([(0,0),(40,0),(0,40)])
@rec
def tiny():
    poly([(120,72),(121,72),(121,73)]); status('tiny'); plane(1); close()
@rec
def deleted():
    poly([(120,72),(160,72),(140,130)],end_=False)
    key('d'); status('after D')
    for p in ((160,112),(120,112)): move(*p); press('l',after=0.9)
    press('e',after=1); waitfor('CENTRE',20); time.sleep(0.6); plane(20); close()
def modify():
    quit_create(); menu(1); waitfor('CENTRE'); time.sleep(1); status('modify')
def modnext():
    """N until the main menu"""
    for i in range(40):
        v=bar(); press('n',after=1)
        if 'MAIN MENU' in screen(): return
        status('after N')
    raise SystemExit('no menu')
@rec
def modreduce(): box(); modify(); key('r'); status('R'); modnext()
@rec
def modmove():
    box(); modify(); press('n',after=1); status('N'); c=centre(); shift_to(c[0]+20,c[1]+10); status('moved'); modnext()
@rec
def modfig():
    rect(60,52,100,92); rect(140,52,180,92); plane(20); close(); close()
    modify(); key('f'); status('F'); key('m'); status('M'); modnext()
@rec
def modmid():
    rect(*CUBE); plane(10); key('m'); plane(20); close()
    modify(); press('n',after=1); status('N'); key('m'); status('M'); modnext()
@rec
def abandoned():
    poly(ngon(16,40)); 
    for z,k in ((2,'m'),(4,'r'),(6,'m')): plane(z); key(k)
    close(); quit_create(); menu(2); time.sleep(2); menu(4); waitfor('Z=000',20); time.sleep(1); box()
@rec
def full():
    poly(ngon(16,40)); n=0
    for z in range(1,60):
        press('n',0.3,0.3); wait_still(1.2,30)
        if 'MEMORY' in screen(): break
        key('m' if z%2 else 'r')
        if 'MEMORY' in screen(): break
        n=z; note('     plane',z,(re.findall(r'MAG= *[0-9]*\.[0-9]+',bar()) or [''])[0])
    note('   full after plane',n,'screen:',screen().replace('\n',' / '))
    press('a',after=3); note('   then:',screen().replace('\n',' / '))
    if 'MAIN MENU' not in screen():
        close(); note('   after close:',screen().replace('\n',' / '))
# ---- display settings saved with the model (all start from the cube)
def looked(turns=(4,4)):
    box(); quit_create(); display(); turn(*turns)
def after_display(): status('saved view'); leave_display()
@rec
def disp(): box(); quit_create(); display(); after_display()
@rec
def rotone(): looked((5,0)); after_display()
@rec
def rottwo(): looked((0,5)); after_display()
@rec
def viewmag(): looked(); dtap('m',4); after_display()
@rec
def viewsmall(): looked(); dtap('r',3); after_display()
@rec
def near(): looked(); dtap('n',4); after_display()
@rec
def far(): looked(); dtap('f',4); after_display()
@rec
def hidden():
    looked(); press('p',after=2); press('h',after=3); wait_still(5,200); picture('hidden-before'); press('q',after=2); wait_still(2); after_display()
def lit(n,a,b):
    looked(); dtap('m',4); shade(a,b,n+'-shaded'); press('q',after=2); wait_still(2); after_display()
for n,a,b in (('lightal','a','l'),('lightac','a','c'),('lightar','a','r'),('lightcc','c','c'),('lightbr','b','r')):
    R[n]=lambda n=n,a=a,b=b: lit(n,a,b)
centre0=(140,92)
if __name__=='__main__':
    xvfb()
    try:
        for name in sys.argv[1:]:
            t=time.time(); note('==',name)
            try:
                fresh(); create(); R[name]()
                if 'MAIN MENU' not in screen(): quit_create()
                save(name)
                if name=='full':
                    menu(6); wait_still(3,90); note('   display after save, same session:',screen().replace('\n',' / '))
                for n,m in vu3d.files(W+'/out/'+name+'.tzx'):
                    v,f,view=vu3d.model(m); note('  SAVED',n,len(v),'v',len(f),'f',view,'%.0fs'%(time.time()-t))
            except (SystemExit,AssertionError,Exception) as e:
                note('  FAIL',name,repr(e)[:600]); picture('fail-'+name)
    finally: end()
