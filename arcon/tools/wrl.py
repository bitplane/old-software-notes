"""List the solids of an ArCon VRML export: name, box in metres (x, height, depth) and number of points. python3 -I wrl.py FILE"""
import re, sys
s = open(sys.argv[1], errors='replace').read()
for i, m in enumerate(re.finditer(r'IndexedFaceSet(.*?)coordIndex\s*\[(.*?)\]', s, re.S)):
    P = [tuple(map(float, p.split())) for p in re.search(r'point\s*\[(.*?)\]', m[1], re.S)[1].replace('\n', '').split(',') if p.strip()]
    col = re.findall(r'diffuseColor ([\d. ]+)', s[:m.start()])
    f = len([1 for t in m[2].replace('\n', '').split(',') if t.strip() == '-1'])
    b = ['%8.4f..%8.4f' % (min(p[k] for p in P), max(p[k] for p in P)) for k in range(3)]
    print('%3d pts %4d faces %4d  x %s  h %s  z %s  col %s' % (i, len(P), f, *b, col[-1] if col else ''))
    if '-p' in sys.argv: print('     ', P)
