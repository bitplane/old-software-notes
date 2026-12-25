"""diff.py A B - unpack two plans and list the runs of bytes that differ, with the f64 and u32 around them."""
import sys, struct, os, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fp
a, b = fp.body(sys.argv[1])[2], fp.body(sys.argv[2])[2]
print(len(a), len(b))
def nums(x, i, j):
    out = []
    for k in range(max(0, i-8), j+1):
        if k+8 <= len(x):
            v = struct.unpack_from('<d', x, k)[0]
            if 0.001 < abs(v) < 1e6 and round(v, 3) == round(v, 9): out.append(f'{k:x}:{v:g}')
    return out
if len(a) == len(b):
    i = 0
    while i < len(a):
        if a[i] != b[i]:
            j = i
            while j < len(a) and any(p != q for p, q in zip(a[j:j+6], b[j:j+6])): j += 1
            print(f'{i:6x}-{j:x}', a[i:j][:16].hex(), b[i:j][:16].hex(), nums(a, i, j)[:4], nums(b, i, j)[:4]); i = j
        else: i += 1
else:
    n = next(k for k in range(min(len(a), len(b))) if a[k] != b[k]); print(f'first difference at {n:x}')
