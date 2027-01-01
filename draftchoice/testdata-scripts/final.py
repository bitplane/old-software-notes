# final.py: opens each saved drawing again after a restart, takes its picture, exports it. Names from the environment (ONLY).
from studio import text,Problem,grab
exec(open(W+'/lib.py').read())
import studio
def export(k,dos):
    s.home(); s.keys('fx'+k,.25); time.sleep(.3); s.key('f'); time.sleep(.15); s.type(dos+'\n'); time.sleep(.2); s.key('o'); time.sleep(.5)
    s.still(.4,40)
    if s.window(): s.key('o'); time.sleep(.5); s.still(.4,40)
    s.home()
def plot(dos):
    s.home(); s.keys('fp',.25); time.sleep(.4); s.key('d'); time.sleep(.4)
    s.choose('HP7470',(200,105,380,240),(396,(118,229))); time.sleep(.4)
    if (studio.np.asarray(grab().crop((374,206,383,215))).astype(int).sum(2)<30).mean()>.15: s.key('c'); time.sleep(.2)
    s.key('o'); time.sleep(.4); s.click(330,246); time.sleep(.3); s.type(dos+'.PLT\n'); time.sleep(.3); s.key('o'); time.sleep(.4); s.key('g'); time.sleep(.8)
    s.still(1.0,60)
    if not s.ready(): s.key('o'); time.sleep(.6); s.still(1.0,60)
    s.home()
s.start()
for dos in os.environ['ONLY'].split():
    t0=time.time()
    try:
        s.home(); s.file('fl',dos); time.sleep(.8); s.still(.6,40); s.home()
        t=' '.join(studio.text(None,(0,0,640,24))); T=[time.time()]
        if dos not in t: raise Problem('wrong file open: '+t)
        grab().save(W+f'/shots/t_{dos}.png')
        s.home(); s.keys('iu'); s.still(.4); s.home(); s.move(600,470,3); time.sleep(.2); grab().crop((3,47,610,452)).save(W+f'/shots/r_{dos}.png')
        T.append(time.time())
        for k in 'pwv': export(k,dos); T.append(time.time())
        plot(dos); T.append(time.time())
        print(dos,'ok',round(time.time()-t0),'steps',[round(b-a) for a,b in zip([t0]+T,T)],flush=True)
    except Problem as e:
        print(dos,'PROBLEM',str(e)[:160],flush=True); grab().save(W+f'/shots/problem_{dos}.png')
        try: s.press(3); time.sleep(.5); s.home()
        except Problem: pass
