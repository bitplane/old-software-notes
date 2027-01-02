import re,sys
b=open(sys.argv[1],'rb').read().decode('cp437')
labels={};scr=0;rows={}
for m in re.finditer(r'STAT(\d\d)(\d\d)(\d\d)|READ(\d\d)(\d\d)(\d\d)(.*?)(?=NEXT|LAST|$)',b,re.S):
    if m.group(1):
        t=b[m.end():m.end()+int(m.group(3))].strip()
        if re.match(r'(FRONT|LEFT|ALWAYS|END OF|You must|-----)',t):
            if rows: print_ = None
            print('#',t)
        elif re.match(r'\s*\d+A?\b',t) or t in('Crotch Total:','CB:','R:'): print('L',int(m.group(1)),int(m.group(2)),t)
        elif t.startswith(('Seam','Floor to hem','Date','Height','Weight','Body side','Measure by','Print side','Monitor','Graphic','Char','Active','Printer','Pattern')): print('L',int(m.group(1)),int(m.group(2)),t)
    else:
        body=m.group(7); f=re.findall(r'Y(F[A-Z0-9_]+)',body) or re.findall(r'\b(F[A-Z0-9_]{3,})',body)
        print('  f',int(m.group(4)),int(m.group(5)),f[0] if f else '?', 'req' if 'LSVAL' in body else '', repr(body[2:2+int(body[:2])]) if 'Y' not in body[:12] else '')
