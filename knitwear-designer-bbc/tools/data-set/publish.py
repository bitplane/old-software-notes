#!/usr/bin/env python3
"""publish.py NAME... : copy NAME.pattern and NAME.prn and a three-piece picture into new/testdata/fine"""
import sys, os, shutil
from PIL import Image
W = os.path.expanduser('~/work/knitwear-designer-bbc')
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../testdata/fine')
os.makedirs(F+'/pictures', exist_ok=True)
for n in sys.argv[1:]:
    shutil.copy(W+'/made/%s.pattern' % n, F+'/%s.pattern' % n)
    if os.path.exists(W+'/made/%s.prn' % n) and os.path.getsize(W+'/made/%s.prn' % n): shutil.copy(W+'/made/%s.prn' % n, F+'/%s.prn' % n)
    ims = [Image.open(p).convert('RGB').crop((0, 42, 700, 600)) for p in (W+'/shots/%s_o%d.png' % (n, i) for i in range(3)) if os.path.exists(p)]
    s = Image.new('RGB', (sum(i.width+6 for i in ims)-6, ims[0].height), (128, 128, 128))
    for k, im in enumerate(ims): s.paste(im, (k*706, 0))
    s.quantize(16, dither=Image.Dither.NONE).save(F+'/pictures/%s.png' % n, optimize=True)
print('copied', len(sys.argv)-1)
