# strays.py FILE... - show the text left over in FastCAD drawings: every run of 4 or more letters (also with a zero byte after each) that isn't one of the names a clean drawing has
import re, sys
known = b'FCW (FastCAD for Windows)|5.16 drawing file.|unnamed|Unnamed view|MERGE|STANDARD|Solid|Hollow|Standard|Arial'.split(b'|')
for p in sys.argv[1:]:
    b = open(p, 'rb').read(); r = []
    for m in re.finditer(rb'[ -~]{4,}|(?:[ -~]\0){3,}', b):
        t = m.group()
        for k in known: t = t.replace(k, b'')
        t = t.replace(b'\0', b'')
        if len(t.strip()) > 3 and re.search(rb'[A-Za-z:\\/]{3}', t): r.append(f'{m.start()}:{t.decode()}')
    print(p.split('/')[-1], ' | '.join(r))
