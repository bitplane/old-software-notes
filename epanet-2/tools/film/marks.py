import json, sys, os
from PIL import Image, ImageDraw
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); log = []
for p in ('part1', 'part2'):
    f = W + '/take/%s.json' % p
    if os.path.exists(f): log += json.load(open(f))
st = None; line = None; out = []
for e in log:
    if e['t'] == 'state': st = e['img']
    if e['t'] == 'line':
        if line: out.append((line, st))
        line = e['id']
out.append((line, st))
if sys.argv[1] == 'marks':
    st = None; out = []
    for e in log:
        if e['t'] == 'state': st = e['img']
        if e['t'] == 'mark': out.append((e['name'], st))
sheet = Image.new('RGB', (4 * 512, -(-len(out) // 4) * 306), 'gray')
for i, (n, im) in enumerate(out):
    x, y = i % 4 * 512, i // 4 * 306
    sheet.paste(Image.open(W + '/take/' + im).convert('RGB').resize((510, 287)), (x, y + 19))
    ImageDraw.Draw(sheet).text((x + 5, y + 4), n, fill='white')
sheet.save(W + '/shots/%s.png' % sys.argv[1])
