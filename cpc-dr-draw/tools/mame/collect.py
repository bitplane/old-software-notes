# collect.py : copy every drawing of manifest.txt to out/NAME.pix, and write re.list
import os, shutil
W = os.path.expanduser('~/work/cpc-dr-draw') if os.path.isdir(os.path.expanduser('~/work/cpc-dr-draw')) else os.path.expanduser('~/work/cpc-dr-draw')
os.makedirs(W + '/out', exist_ok=True); os.makedirs(W + '/rein', exist_ok=True)
out = []
for n, (name, src) in enumerate(l.split() for l in open(W + '/manifest.txt')):
    run, f = src.split('/')
    p = W + '/runs/%s/files/%s' % (run, f if '.' in f else f + '.PIX')
    ext = 'bak' if f.endswith('.BAK') else 'pix'
    shutil.copy(p, W + '/out/%s.%s' % (name, ext))
    cp = f.split('.')[0]
    d = W + '/rein/%02d' % n; os.makedirs(d, exist_ok=True); shutil.copy(p, d + '/' + cp + '.PIX')
    out.append('%s %s/%s.PIX' % (name, d.replace(os.path.expanduser('~/tmp/oldcad-box/'), os.path.expanduser('~/tmp/')), cp))
open(W + '/re.list', 'w').write('\n'.join(out) + '\n')
print(len(out))
