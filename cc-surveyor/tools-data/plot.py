# plot.py - variants of the plot settings of the survey EVERY, each under its own name, then DXF of every survey
from d import *
import shutil
S=D+'/c/S/'
def down(k):
    for _ in range(k): s.key('Down'); s.quiet(.1)
    s.key('Return'); s.quiet(.3)
def menu(a,b):
    s.esc(3); s.menu(a,b); time.sleep(.4)
def toggle(k):       # 1 cross 2 number 3 elevation 4 description 5 line, 6-12 layers 1-7
    menu('p','Layer display'); down(k); s.pick('< OK'); s.esc(3)
def pens(*P):
    menu('p','Multi-pen'); s.pick('Multi-pen'); time.sleep(.5)
    for k,pen in P: s.pick({1:'POINT CROSS',5:'LINE/CURVE',6:'CONTROL',8:'BOUNDARY'}[k]); s.say(pen)
    for i in range(20):
        if grab().getpixel((352,327))[:3]==(170,0,0): break
        s.key('Down'); s.quiet(.1)
    else: raise Problem('no OK in the pen box')
    s.key('Return'); s.quiet(.3); s.esc(3)
def scale(k): menu('p','Scale'); s.say(k)
def sheet(what,*user):
    menu('p','Origin'); s.pick(what); time.sleep(.5)
    if user: s.say(*user); time.sleep(.5)
    s.key('space'); time.sleep(.8)
def tofile(name):
    menu('p','plot to File'); s.key('y'); time.sleep(2.5); s.esc(2)
    if not os.path.exists(f'{D}/c/CC/{name}.PLF') or not os.path.exists(S+name+'.SET'): raise Problem('no plot of '+name)
def origin_picture(name):
    menu('p','View plot'); time.sleep(.8)
def variant(name,before=(),sc=40,sh_=('A ',)):
    for e in ('CCC','LAY'): shutil.copy(S+'EVERY.'+e,S+name+'.'+e)
    fresh('plot'); s.open(name)
    for f in before: f()
    scale(sc); sheet(*sh_); tofile(name); print('ok',name,flush=True)
def dm():
    menu('s','Config plot'); s.pick('Houston'); s.pick('COM1'); s.pick('9600,E,7,1'); s.esc(3)
def hp():
    menu('s','Config plot'); s.pick('Hewlett'); s.pick('COM1'); s.pick('9600,E,7,1'); s.esc(3)
V=dict(SBASE={},SSCALE=dict(sc=20),SSHEETB=dict(sh_=('B ',)),SSHEETE=dict(sh_=('E ',)),
 SUSER=dict(sh_=('USER','12','15')),SROT30=dict(before=(lambda:(menu('p','Rotate'),s.say(30)),)),
 STEXT=dict(before=(lambda:(menu('p','Text height'),s.say('0.2')),)),SPARTS=dict(before=(lambda:toggle(2),lambda:toggle(3))),
 SLAYOFF=dict(before=(lambda:toggle(8),)),SPENS=dict(before=(lambda:pens((5,2),(8,5)),)),SDM=dict(before=(dm,)))
for n in sys.argv[1:]: variant(n,**V[n])
