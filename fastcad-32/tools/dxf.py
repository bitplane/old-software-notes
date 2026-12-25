# dxf.py DXF... - list the blocks and entities of a DXF, one a line
import sys
for p in sys.argv[1:]:
    L = [l.strip() for l in open(p, encoding='latin1')]; s = ''; E = []
    for c, v in zip(L[::2], L[1::2]):
        if c == '0': E.append([v])
        elif E: E[-1].append((c, v))
    print('==', p.split('/')[-1])
    for e in E:
        if e[0] == 'SECTION': s = e[1][1]
        if s in ('BLOCKS', 'ENTITIES') and e[0] not in ('SEQEND', 'SECTION', 'ENDSEC', 'EOF', 'ENDBLK') or e[0] == 'LAYER': print(' ', e[0], ' '.join(f'{a}={b}' for a, b in e[1:] if a not in ('5', '330', '100', '30', '31', '32', '33')))
