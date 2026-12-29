"""read3d.py FILE.3d - 3D Mini-Painter body: prints angle step, then one "x y" line per point (standard library only)."""
import sys
def read(path):
    v = open(path, 'rb').read().split(b'\x1a')[0].replace(b',', b' ').split()
    step, n = int(v[0]), int(v[1])
    return step, [(float(v[2+2*i]), float(v[3+2*i])) for i in range(n)]
if __name__ == '__main__':
    step, pts = read(sys.argv[1]); print('step', step)
    for x, y in pts: print('%g %g' % (x, y))
