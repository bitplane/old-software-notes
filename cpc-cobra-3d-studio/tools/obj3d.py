#!/usr/bin/env python3
"""obj3d.py FILE.OBJ... - read 3D Studio (Cobra Soft, Amstrad CPC) object files."""
import sys
def read(path):
    d = open(path, 'rb').read().split(b'\x1a')[0]
    ln = d.decode('latin1').split('\r\n')
    h = [int(x) for x in ln[0].split()]
    maxp, maxe, maxf, maxk, np, ne, nf, k = h
    i, pts, edges = 1, [], []
    for _ in range(np):
        pts.append((ln[i], tuple(float(x) for x in ln[i+1].split()))); i += 2
    for _ in range(ne):
        edges.append(tuple(int(x) for x in ln[i].split())); i += 1
    nums = []
    while len(nums) < nf * k:
        nums += [int(x) for x in ln[i].split()]; i += 1
    faces = [nums[j*k:(j+1)*k] for j in range(nf)]
    return dict(header=h, points=pts, edges=edges, faces=faces)
if __name__ == '__main__':
    for p in sys.argv[1:]:
        try:
            o = read(p)
            n = [q[0] for q in o['points']]
            print(p.split('/')[-1], o['header'], ' '.join(''.join(n[v-1] for v in f if v) for f in o['faces'])[:90])
            if len(sys.argv) < 5: print('  points', o['points'], '\n  edges', ' '.join(n[a-1]+n[b-1] for a, b in o['edges']))
        except Exception as e:
            print(p.split('/')[-1], 'ERROR', repr(e))
