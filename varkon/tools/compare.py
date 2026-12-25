"compare.py NAME... - draw save/NAME/NAME.RES in the window that NAME.JOB holds and lay it over shots/NAME.png: how much of each has the other near it"
import sys, os; B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B+'/tools')
import varkon as v; from PIL import Image, ImageDraw, ImageFilter, ImageChops
def ink(m): return sum(m.histogram()[1:])
def one(n, save):
    r = v.Res(open(f'{B}/save/{n}/{n}.RES','rb').read()); j = v.Job(open(f'{B}/save/{n}/{n}.JOB','rb').read()); w = j.windows[0]['win']; look = v.looker(j.view['dir'])
    s = Image.open(f'{B}/shots/{n}.png').convert('RGB'); s = s.crop((0, s.size[1]-760, 900, s.size[1])) if s.size[1] > 760 else s
    sx, sy = 851/(w[1]-w[0]), 760/(w[3]-w[2]); mine = Image.new('L', s.size); d = ImageDraw.Draw(mine); skip = Image.new('L', s.size); k = ImageDraw.Draw(skip); solid = Image.new('L', s.size); q = ImageDraw.Draw(solid)
    off = set(i for i, x in enumerate(j.on) if x)
    for pen, lev, st, da, pts, e in v.strokes(r.items, 65/sx):
        p = [look(a) for a in pts]; p = [(49.5+(x-w[0])*sx, 760-(y-w[2])*sy) for x, y in p]
        if lev in off or pen == 0: continue
        if st == 9: k.polygon(p, fill=255); k.line(p, fill=255, width=14); continue
        if e['kind_'] in ('csys',): k.line(p, fill=255, width=22); continue
        if e['kind_'] == 'point': k.ellipse((p[0][0]-9,p[0][1]-9,p[0][0]+9,p[0][1]+9), fill=255); continue
        d.line(p, fill=255)
        if st == 0: q.line(p, fill=255)
    k.rectangle((0,0,52,310), fill=255); k.rectangle((52,725,330,760), fill=255)
    scr = Image.eval(s.convert('L'), lambda c: 255 if c < 200 else 0); keep = Image.eval(skip, lambda c: 0 if c else 255)
    scr, mine, solid = (ImageChops.multiply(a, keep) for a in (scr, mine, solid)); fat = lambda a: a.filter(ImageFilter.MaxFilter(5))
    a = ink(ImageChops.multiply(solid, fat(scr))); b = ink(ImageChops.multiply(scr, fat(mine)))
    print('%-10s mine on the screen %5.1f%% of %5d   screen in mine %5.1f%% of %5d' % (n, 100*a/max(1,ink(solid)), ink(solid), 100*b/max(1,ink(scr)), ink(scr)))
    if save: Image.merge('RGB', [ImageChops.invert(x) for x in (mine, scr, scr)]).save(f'{B}/shots/over-{n}.png')
for n in sys.argv[1:]:
    if n != '-s':
        try: one(n, '-s' in sys.argv)
        except Exception as x: print(n, type(x).__name__, x)
