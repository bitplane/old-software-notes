# Open every plan in names.txt after a restart, check the title, take a picture, export DXF.
import subprocess, os, sys, shlex, re, time
W = os.environ['OC_WORK']; C = W + '/hd/C/3DHOME/'
def g(s): subprocess.run(['timeout', '90', 'python3', '-I', W + '/scripts/g.py'] + shlex.split(s), check=True)
def norm(t): return re.sub(r'[^A-Z0-9]', '', t.upper()).replace('O','0').replace('I','1').replace('L','1')
def title(n):
    subprocess.run(['convert', W+'/shots/R_%s.png'%n, '-crop', '800x18+0+0', '+repage', '-resize', '400%', '-colorspace', 'Gray', '-negate', '-threshold', '50%', W+'/shots/title.png'], check=True)
    return subprocess.run(['tesseract', W+'/shots/title.png', '-', '--psm', '7'], capture_output=True, text=True).stdout.strip()
def bits(p):
    run = lambda extra: subprocess.run(['convert', p, '-crop', '500x18+150+0', '+repage', '-colorspace', 'Gray', '-threshold', '60%'] + extra + ['gray:-'], check=True, capture_output=True).stdout
    b = run([])
    return run(['-negate']) if b.count(255) > len(b) // 2 else b
ESC = 'key Escape : key Escape : '
for f in open(W + '/names.txt').read().split():
    stem, ext = f.split('.')
    tag = stem if ext == 'PL1' else stem + ext[-1]
    if os.path.exists(W + '/shots/R2_%s.png' % tag): continue
    pb = C + stem + '.PB' + ext[-1]
    t0 = time.time()
    g(ESC + 'key alt+f : type l : sleep 1 : type n : sleep .7 : ' + ESC + 'key alt+f : type o : sleep 1.5 : type %s : key Return : sleep 3 : move 700 500 : sleep .5 : shot R_%s' % (f.lower(), tag))
    ref = W + '/shots/%s.png' % stem
    same = ext == 'PL1' and os.path.exists(ref) and bits(ref) == bits(W + '/shots/R_%s.png' % tag)
    t = title(tag)
    opened = os.path.exists(pb) and os.path.getctime(pb) > t0 - 2
    if not same and not opened and norm(stem + ext) not in norm(t):
        print(f, 'TITLE?', repr(t), flush=True)
        continue
    os.rename(W + '/shots/R_%s.png' % tag, W + '/shots/R2_%s.png' % tag)
    dxf = tag.upper() + '.DXF'
    if not os.path.exists(C + dxf):
        g('key alt+f : type ed : sleep 1.5 : type %s : key Return : sleep 2' % dxf.lower())
    print(f, 'ok', 'title' if same or norm(stem + ext) in norm(t) else 'backup-file', os.path.exists(C + dxf), flush=True)
