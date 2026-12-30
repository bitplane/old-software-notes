# look.py TAKE OUT cue...: the screen at the end of each cue, and when it last changed
import sys, os, glob, bisect
from PIL import Image, ImageDraw
t = sys.argv[1]; fr = sorted(int(os.path.basename(p)[:-4]) for p in glob.glob(t + '/f/*.png'))
ev = [(int(f), s[2:]) for f, s in (l.rstrip('\n').split('\t', 1) for l in open(t + '/events.log') if '\t' in l) if s.startswith('M ')]
span = {n: (f, ev[i + 1][0]) for i, (f, n) in enumerate(ev[:-1])}
tiles = []
for n in sys.argv[3:]:
    a, b = span[n]; last = fr[bisect.bisect_left(fr, b) - 1]
    cnt = bisect.bisect_left(fr, b) - bisect.bisect_left(fr, a)
    print(n, (a, b), 'last change', last, '(%.1f s in)' % ((last - a) / 50), cnt, 'screens')
    im = Image.open('%s/f/%06d.png' % (t, last)).convert('RGB').resize((768, 544), Image.NEAREST)
    ImageDraw.Draw(im).text((4, 530), n, fill=(255, 255, 255)); tiles.append(im)
sh = Image.new('RGB', (1536, 544 * ((len(tiles) + 1) // 2)), 'white')
for k, im in enumerate(tiles): sh.paste(im, (k % 2 * 768 + 0, k // 2 * 544))
sh.save(sys.argv[2])
