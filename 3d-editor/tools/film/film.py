"""film.py [LINE...] - one step for each group of lines in the script, in order. Prints how long each takes. Pictures: shots/k-*.png"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import f; from f import *
KIT=[]
def snap(n): go('w:.3',f's:k-{n}')
def item(i):
    "picks item i with the arrow in the info box. Front view only: a click on an empty spot lets go first"
    nosel()
    for _ in range(i+1): I(424,369)
def A(): shade(-150); snap('shade'); paint(0)
def B(): bulb(); bulbcolour(); paint(6); snap('bulb')
def C(): cord(); paint(3); snap('lamp')
def D(): newobject('Stool'); stool(); paint(2); snap('stool')
def E1(): newobject('Kitchen'); table(); paint(1); snap('table')
def E2():
    for q in((-270,-600,0),(270,-600,0),(0,-600,-270),(0,-600,270)): put(1,*q)
    snap('stools')
def F1(): line((-240,-150,0),(0,-10,0)); paint(4); snap('low')
def F2(): line((-240,-80,0),(240,-80,0)); paint(4); snap('level')
def F3(): edit(0); put(2,0,0,0); nosel(); go('k:F6','w:.6'); snap('short')
def G1(): item(3); go('k:Delete','w:.6'); snap('alone')
def G2(): lamp(-350,700,-450); nosel(); viewer(90,-32,-283); view('persp'); snap('eye-short'); preview('k-seen')
def H1(): view('xy'); item(0); deeper(-300); snap('deeper'); done(); snap('big'); scale(.2,.2,.2); paint(0); snap('deep-alone')
def H2(): view('persp'); snap('eye-deep'); preview('k-hidden')
def I1(): view('xy'); put(2,0,0,0); nosel(); snap('deep')
def J1(): edit(2); item(5); go('k:Delete','w:.6'); item(5); go('k:Delete','w:.6'); snap('nolines')
def J1b(): plane4((-700,-600,-500),(-700,-600,1500),(700,-600,1500),(700,-600,-500)); paint(5); edit(0)
def J1c(): tool('select'); bg(); go('k:Control_L+a','w:.6'); typ(266,392,0,130,0); nosel(); snap('lifted')
def J2(): viewer(20,18,-4500); view('persp'); nosel(); snap('persp'); preview('k-final')
def keep(n): go(f'c:{300+OX},60','k:F3','w:1',f'u:HostFS::HostFS.$.Drawings.{n}','k:Return','w:1.5')      # off camera, only in the run for the test data
def S0(): go('m:320,190','w:2'); tool('sweep'); go('w:1'); I(555,399); go('w:1'); tool('select'); go('w:1','n:560,300','w:2.5','k:Escape','w:1')      # the empty scene, a tool, the menu
def S1():
    "off camera: opens the short shade with the kitchen, puts the lamp in and the viewer on the stool"
    close(); cmd('Filer_Run HostFS::HostFS.$.Drawings.lampshort'); go('w:1.5','g:300,386,300,60','w:.6'); big(); view('xy'); lamp(-350,700,-450); nosel(); viewer(90,-32,-283); view('persp'); bg()
def S2(): preview('k-blank',45)
def F3s(): keep('lampshort')
def I1s(): keep('lampdeep')
def K0(): cmd('Filer_OpenDir HostFS::HostFS.$.Kitchen 1780 900 250 300')     # off camera
def K():
    bg(); go('k:F3','w:1','u:lampshade','w:.5'); snap('savebox'); go('g:509,387,950,408','w:1.5'); snap('saved')
if __name__=='__main__':
    ALL='A B C D E1 E2 F1 F2 F3 G1 G2 H1 H2 I1 J1 J1b J1c J2 K0 K'.split(); T0=time.time()
    if sys.argv[1:]: ALL=sys.argv[1:]
    else: start()
    if '-n' in ALL: ALL.remove('-n'); f.NCOL=7
    print(f'start {time.time()-T0:.0f} s',flush=True)
    for n in ALL: t=time.time(); globals()[n](); print(f'{n:4}{time.time()-t:7.1f} s  at {time.time()-T0:6.0f}',flush=True)
