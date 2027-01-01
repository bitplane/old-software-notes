# Makes the drawings of testdata/fine: jobs.py NAME... (uses drv.py, f.py and the VICE snapshots editor, fl, rot of how-to.md).
exec(open(__file__.rsplit('/',1)[0] + '/drv.py').read())
import obread, math
def sq(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
SQ = sq(130,70,190,130)
LSH = [(130,60),(150,60),(150,110),(190,110),(190,130),(130,130)]
TRI = [(130,70),(190,70),(190,130)]
A, B, C = sq(110,60,130,80), sq(170,90,200,120), sq(120,120,130,130)
JOBS = {}
def job(f): JOBS[f.__name__.replace('_','-')] = f; return f
def first(pts): start('fl'); shape(pts)          # first surface, left blinking
def one(pts): first(pts); fix()
def moved(k, v, pts=SQ): first(pts); tr(k, v); fix()
def menu(x_, key): bar(x_); wp_(3); still(); typ(key); wp_(2); still()
def rule(n): menu(288, 'e'); typ('%d\r' % n); wp_(3); still()
def rot(pts, facets, angle=360, r=0, name='ko', new=True, tries=12):
    if new: start('rot')
    else: bar(95); wp_(2)
    shape(pts, close=False); K('End'); wp_(2); still()
    typ('%d\r' % facets); wp_(1.5); still(); typ(str(angle).ljust(4) + '\r'); wp_(1.5); still(); typ('%d\r' % r); wp_(1.5); still()
    typ(name + '\r'); wp_(3); ready(tries); fix()
def mallm(name): menu(191, 'h'); typ(name + '\r'); wp_(3); still()
def ball(n, rad=50):
    return [(round(160 - rad*math.cos(math.pi*i/n)), round(180 - rad*math.sin(math.pi*i/n))) for i in range(n+1)]
@job
def base(): one(SQ)
@job
def penta(): one([(130,70),(160,50),(190,70),(180,130),(140,130)])
@job
def lshape(): one(LSH)
@job
def bowtie(): one([(130,70),(190,130),(190,70),(130,130)])
@job
def poly30(): one([(round(160+60*math.cos(2*math.pi*i/30)), round(100+60*math.sin(2*math.pi*i/30))) for i in range(30)])
@job
def two_ab(): one(A); surf(B); fix()
@job
def two_ba(): one(B); surf(A); fix()
@job
def move4(): moved(4, 40)
@job
def move4n(): moved(4, -25)
@job
def move6frac(): moved(6, 12.3)
@job
def move6tiny(): moved(6, 0.1)
@job
def move6round(): moved(6, 12.36)
@job
def move6big(): moved(6, 3000)
@job
def move6over(): moved(6, 3300)
@job
def move5neg(): moved(5, -3000)
@job
def turn1(): moved(1, 30)
@job
def turn2(): moved(2, 30)
@job
def turn3(): moved(3, 30)
@job
def scale8(): moved(8, 2)
@job
def scale9(): moved(9, 0.5)
@job
def scale0(): moved(0, 3)
@job
def mirrorl(): moved(9, -1, LSH)
@job
def dup2(): first(SQ); dup(); tr(4, 60); fix()
@job
def prism3(): first(TRI); dup(); tr(4, 40); join(); fix()
@job
def prisml(): first(LSH); dup(); tr(4, 40); join(); fix()
@job
def deep7(): first(SQ); dup(); tr(4, 60); join(); fix(); menu_form(7, 2)
def menu_form(k, v):                      # editor Form: everything
    bar(143); wp_(3); still(); tr(k, v); K('End'); wp_(3)
def leaf(): menu(288, 'a'); wp_(3)
def vrule(n): K('v'); wp_(3); still(); shot('vv'); typ('%d\r' % n); wp_(4)
def leafout(): K('End'); wp_(4); still()
@job
def rulev1(): one(SQ); leaf(); vrule(1); leafout()
@job
def rulev2(): one(SQ); leaf(); vrule(2); leafout()
def rules012(): three(); leaf(); K('plus'); wp_(8); K('v'); wp_(8); typ('1'); wp_(2); shot('p2'); typ('\r'); wp_(5); K('plus'); wp_(8); K('v'); wp_(8); typ('2'); wp_(2); shot('p4'); typ('\r'); wp_(5); leafout()
@job
def rulemix(): rules012()
def three(): one(A); surf(B); fix(); surf(C); fix()
@job
def three3(): three()
@job
def delfirst(): three(); leaf(); shot('leaf'); K('l'); wp_(5); leafout()
@job
def rotcyl(): rot([(130,150),(190,150)], 8, name='cyl')
@job
def rotcap(): rot([(130,180),(130,150),(190,150),(190,180)], 6, name='cap')
@job
def rothalf(): rot([(130,150),(190,150)], 4, angle=180, name='half')
@job
def rotring(): rot([(140,140),(180,140),(180,160),(140,160),(140,140)], 6, name='ring')
@job
def rotball(): rot(ball(6), 8, r=2, name='ball')
@job
def rotr3(): rot([(130,150),(190,150)], 8, r=3, name='cyl')
@job
def rotr1(): rot([(130,150),(190,150)], 8, r=1, name='cyl')
@job
def rotbig(): rot(ball(12, 70), 24, r=2, name='big', tries=80)
@job
def rotover(): rot(ball(12, 70), 32, r=2, name='over', tries=100)
@job
def mac_all(): three(); mallm('mix')
@job
def mac_two():
    rot([(130,150),(160,150)], 4, name='aa'); rot([(170,140),(190,140)], 3, name='bb', new=False)
@job
def mac_twice():
    one(A); mallm('aa'); menu(191, 'g'); typ('aa\r'); wp_(3); still(); shot('ins1'); typ('bb\r'); wp_(3); ready(); shot('ins2'); tr(6, 50); fix()
@job
def mac_after(): one(A); mallm('aa'); surf(B); fix()
@job
def delmac():
    one(A); mallm('aa'); surf(B); fix(); menu(288, 'c'); typ('aa\r'); wp_(5); shot('dm'); K('l'); wp_(3); still()
@job
def ma_mix():
    rules012(); mallm('mix'); menu(191, 'b'); attach(DATA); typ('mix\r'); wp_(3); still(); shot('mab'); typ('\r'); wp_(6); still()
    shot('mab2'); attach(W + '/disks/work.d64'); wp_(1); K('End'); wp_(4); still()
def zmv(d, t): joy(d, t); time.sleep(3)
def corner(n): time.sleep(2); K('asciicircum'); time.sleep(3); shot('z%d' % n)
@job
def zline():
    start('editor'); bar(236); wp_(4); still(); zmv('left', 0.6); corner(1); zmv('right', 1.0); corner(2); K('End'); wp_(5); still()
@job
def zrule2():
    start('editor'); rule(2); bar(236); wp_(4); still(); zmv('left', 0.6); corner(1); zmv('right', 1.0); corner(2); zmv('down', 0.8); corner(3); K('End'); wp_(5); still()
@job
def zdraw():
    start('editor'); bar(236); wp_(3); still()
    def mv(d, t): joy(d, t); time.sleep(1)
    mv('left', 0.6); mv('up', 0.4); K('asciicircum'); mv('right', 1.0); K('asciicircum')
    mv('down', 0.6); joy('fire+up', 0.7); time.sleep(1); K('asciicircum'); shot('zd'); K('End'); wp_(3); still()
KEYS_EXTRA = None
def run(name):
    subprocess.run(['c1541', DATA, '-delete', 'ob.' + name.replace('-', '')] + (['-delete', 'ma.mix'] if name == 'ma-mix' else []), capture_output=True)
    JOBS[name]()
    shot('ed-' + name); ex(); shot('ex-' + name); save(name.replace('-', '')); shot('sv-' + name)
    n = name.replace('-', '')
    f = W + '/out/ob.%s.seq' % n
    if extract('ob.%s,s' % n, f):
        o = obread.read(f); pts = [p for s in o['surfaces'] for p in s['points']]
        rng = [(min(p[i] for p in pts), max(p[i] for p in pts)) for i in range(3)] if pts else None
        log(name, 'size', o['size'], o['header'], o['names'], [s['flag'] for s in o['surfaces']][:6], rng if len(o['surfaces']) > 2 else [s['points'] for s in o['surfaces']])
for n in sys.argv[1:]:
    try: run(n)
    except BaseException as e: log(n, 'FAILED', repr(e)[:200])
    if n == 'ma-mix': extract('ma.mix,s', W + '/out/ma.mix.seq')
