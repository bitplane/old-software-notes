"names.py FILE.MBS FILE.MBO ... - learn which number stands for which procedure or function, by walking source and tree side by side"
import sys, re; sys.path.insert(0, __file__.rsplit('/',1)[0]); import varkon as v
got = dict(v.NAMES)
for s, m in zip(sys.argv[1::2], sys.argv[2::2]):
    src = open(s).read(); src = re.sub(r'!.*', '', src); body = src.split('BEGINMODULE')[1]; body = re.sub(r'"[^"]*"', '""', body)
    try: x = v.Mbo(open(m,'rb').read())
    except v.Bad as e: print(m, e); continue
    loc = {y[0].lower() for y in x.syms.values()}
    a = [w.lower() for w in re.findall(r'([A-Za-z_][A-Za-z_0-9]*)\s*\(', body) if w.lower() not in loc]
    b = [w for w in re.findall(r'((?:GEO|FUNC|PROC)-\d+|[A-Za-z_][A-Za-z_0-9]*)\(', re.sub(r'"[^"]*"','""',x.text.split('BEGINMODULE')[1])) if w.lower() not in loc]
    if len(a) != len(b): print(m, 'does not match', len(a), len(b)); continue
    for p, q in zip(a, b):
        k = re.match(r'(GEO|FUNC|PROC)(-\d+)$', q)
        if k:
            n = int(k[2])
            if got.get(n, p) != p: print('conflict', n, p, got[n])
            got[n] = p
        elif q.lower() != p: print(m, p, q)
print(got)
