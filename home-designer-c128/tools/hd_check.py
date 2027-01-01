#!/usr/bin/env python3
"""Compare hd_read's numbers for testdata/fine/ with the numbers that were typed or picked.
Usage: python3 -B hd_check.py ../testdata/fine"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hd_read import read

def L(layer, x1, y1, x2, y2): return ('line', layer, [x1, y1, x2, y2])
def B(layer, x, y, w, h, rot=0):          # box: centre, width, height, rotation (degrees)
    a, b = w / 2 * 1.414, h / 2 * 1.414
    if h > w: a, b, rot = b, a, rot + 90
    return ('circle', layer, [x, y, a, b], 4, rot)
def A(layer, x, y, r, start, stop): return ('circle', layer, [x, y, r, r], 0, 0, start, stop)

LAY = [L(n, 4, 14 - 2 * n, 12, 14 - 2 * n) for n in range(1, 6)]
BASE = B(1, 8, 7, 8, 6)
ARC = A(1, 8, 8, 4, 0, 180)
S = math.sqrt(3) / 2
EXPECT = {
 'lay1': LAY[:1], 'lay12': LAY[:2], 'lay123': LAY[:3], 'lay1234': LAY[:4], 'lay12345': LAY,
 'lay-exc3': LAY, 'lay-new2': [LAY[0]] + LAY[2:], 'lay3-only': [L(3, 4, 12, 12, 12)],
 'box-base': [BASE], 'box-reversed': [BASE], 'box-layer2': [B(2, 8, 7, 8, 6)],
 'box-copy': [BASE, B(1, 16, 7, 8, 6)], 'box-moved': [B(1, 12, 9, 8, 6)],
 'box-rot45': [B(1, 8, 7, 8, 6, 45)], 'box-rot90': [B(1, 8, 7, 8, 6, 90)],
 'box-rot30c': [B(1, 4 + 4 * S - 3 * .5, 4 + 4 * .5 + 3 * S, 8, 6, 30)],
 'box-mirrored': [B(1, 16, 7, 8, 6)], 'box-tall': [B(1, 6, 8, 4, 12)], 'box-square': [B(1, 6, 6, 4, 4)],
 'box-tiny': [B(1, 4.044, 4.056, 1 / 11.25, 1 / 9)],
 'arc-base': [ARC], 'arc-sides8': [ARC], 'arc-layer2': [A(2, 8, 8, 4, 0, 180)],
 'arc-reversed': [A(1, 8, 8, 4, 180, 360)], 'arc-across0': [A(1, 8, 8, 4, 270, 450)],
 'arc-quarter': [A(1, 8, 8, 4, 0, 90)], 'arc-3quarters': [A(1, 8, 8, 4, 90, 360)],
 'arc-moved': [A(1, 8 + 13 / 11.25, 8 + 29 / 9, 4, 0, 180)], 'arc-copy': [ARC, A(1, 8, 8 - 55 / 9, 4, 0, 180)],
 'arc-rot90': [A(1, 8, 8, 4, 90, 270)], 'arc-mirrored-h': [A(1, 8, 8, 4, 180, 360)],
 'arc-mirrored-v': [A(1, 8, 8, 4, 90, 180)],
 'len-half': [L(1, 8, 8, 8.5, 8)], 'len-3p25': [L(1, 8.089, 4, 8.089, 7.25)],
 'len-001': [L(1, 8, 8, 8.001, 8)], 'len100-right': [L(1, 4, 8, 22, 8)], 'len100-up': [L(1, 8, 4, 8, 16)],
 'len3-left': [L(1, 9, 8, 12, 8)], 'len3-down': [L(1, 8, 7, 8, 10)],
 'moved-off-left': [L(1, 0, 8, 1.956, 8)], 'point': [], 'empty': [],
 'three-pairs': [L(1, 4, 12, 8, 10), L(1, 12, 4, 16, 6), L(1, 8, 2, 8, 14)],
 'mixed': [L(1, 4, 12, 16, 12), L(4, 17.778, 2, 17.778, 14), B(2, 6, 4, 4, 4), A(3, 14, 6, 2, 360, 540)],
}

def same(want, got):
    kind, layer, nums = want[:3]
    if got['kind'] != kind or got['layer'] != layer: return False
    have = [got[k] for k in (('x1', 'y1', 'x2', 'y2') if kind == 'line' else ('x', 'y', 'a', 'b'))]
    if any(abs(p - q) > 0.07 for p, q in zip(nums, have)): return False
    if kind == 'line': return True
    sides, rot = want[3], want[4]
    if got['sides'] != sides or abs(math.degrees(got['rot_rad']) - rot) > 1: return False
    if sides == 0:
        st, sp = want[5], want[6]
        if abs((math.degrees(got['start_rad']) - st + 180) % 360 - 180) > 2: return False
        if abs((got['stop_rad'] - got['start_rad']) * 180 / math.pi - (sp - st)) > 3: return False
    return True

if __name__ == '__main__':
    d = sys.argv[1]; bad = n = 0
    for name, want in EXPECT.items():
        p = os.path.join(d, name + '.seq')
        if not os.path.exists(p): print(name, 'MISSING'); bad += 1; continue
        got = read(p)[1]; n += 1
        if len(got) != len(want) or not all(same(w, g) for w, g in zip(want, got)):
            print(name, 'DIFFERS', got); bad += 1
    print('%d files checked, %d wrong or missing' % (n, bad))
