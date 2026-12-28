#!/usr/bin/env python3
# Heuristic list of VB6 form controls: form, type, name, caption, preceding array index.
import re, struct, sys
d = open(sys.argv[1], 'rb').read()
T = {0:'Picture',1:'Label',2:'TextBox',3:'Frame',4:'Button',5:'Check',6:'Option',7:'Combo',8:'List',
     9:'HScroll',10:'VScroll',11:'Timer',13:'Form',19:'Menu',22:'Shape',23:'Line',24:'Image',255:'OCX'}
rx = re.compile(rb'(?<=\x00)([A-Za-z][A-Za-z0-9_]{0,39})\x00', re.S)
forms = []
for m in rx.finditer(d):
    n = m.group(1); s = m.start()
    if s < 3 or struct.unpack_from('<H', d, s-3)[0:1] == None: pass
    # name is preceded by u16 length and a zero byte is its terminator
    ok = None
    for start in (s, ):
        if struct.unpack_from('<H', d, start-2)[0] == len(n): ok = start
    if ok is None: continue
    p = m.end(); t = d[p]
    if t not in T: continue
    p += 1
    cap = ''
    if t == 255:
        l = struct.unpack_from('<H', d, p)[0]
        cap = d[p+2:p+2+l].decode('latin1') if 0 < l < 80 else ''
    elif d[p] == 1:
        l = struct.unpack_from('<H', d, p+1)[0]
        if l < 2000: cap = d[p+3:p+3+l].decode('latin1')
    if t in (2,7,8) or (cap and not all(c.isprintable() or c in '\r\n' for c in cap)): cap = ''
    if t == 255 and cap.startswith('Threed.'):
        nx = rx.search(d, m.end() + len(cap) + 4)
        q = m.end() + 3 + len(cap)
        chunk = d[q:q+160]
        f = re.search(rb'MS Sans Serif(.)\x00', chunk, re.S)
        if f:
            l = f.group(1)[0]; a = q + f.end(); text = d[a:a+l].decode('latin1')
            if l and text.isprintable(): cap += ' : ' + text
    if t == 13: print('\n=== %s  "%s"  @%x' % (n.decode(), cap, s))
    else: print('%06x %-8s %-28s %r' % (s, T[t], n.decode(), cap))
