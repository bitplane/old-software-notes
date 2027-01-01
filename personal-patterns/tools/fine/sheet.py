"""sheet.py OUT NAME... : contact sheet of out/NAME.png with labels; prints a summary of each file"""
import sys, os, subprocess
W = os.path.expanduser('~/work/personal-patterns')
sys.path.insert(0, os.path.expanduser('~/oldcad-data/programs/personal-patterns/new/notes/tools'))
sys.dont_write_bytecode = True
from ptnread import read_ptn
out, names = sys.argv[1], sys.argv[2:]
args = ['montage', '-pointsize', '13']
for n in names:
    args += ['-label', n, f'{W}/out/{n}.png']
    side, pl, empty = read_ptn(open(f'{W}/wine/drive_c/PP/fine/{n}.ptn', 'rb').read())
    pts = [p for l in pl for p in l]
    s = f'{n}: {side} polys={len(pl)} pts={len(pts)} empty={empty}'
    if len(pts) <= 8: s += ' ' + ' | '.join(' '.join('%g,%g' % (round(x,3), round(y,3)) for x, y in l) for l in pl)
    else: s += ' x %g..%g y %g..%g' % tuple(round(v, 3) for v in (min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)))
    print(s)
args += ['-tile', '4x', '-geometry', '270x290+3+3', out]
subprocess.run(args, check=True)
