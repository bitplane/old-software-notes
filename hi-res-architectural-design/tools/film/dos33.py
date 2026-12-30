#!/usr/bin/env python3
"""List or extract files of an Apple DOS 3.3 disk image (.do/.dsk).  usage: dos33.py IMAGE [OUTDIR]
Applesoft programs are also written out detokenized as NAME.bas."""
import sys, os
TOKENS = ("END FOR NEXT DATA INPUT DEL DIM READ GR TEXT PR# IN# CALL PLOT HLIN VLIN HGR2 HGR HCOLOR= HPLOT DRAW XDRAW HTAB HOME ROT= "
 "SCALE= SHLOAD TRACE NOTRACE NORMAL INVERSE FLASH COLOR= POP VTAB HIMEM: LOMEM: ONERR RESUME RECALL STORE SPEED= LET GOTO RUN IF "
 "RESTORE & GOSUB RETURN REM STOP ON WAIT LOAD SAVE DEF POKE PRINT CONT LIST CLEAR GET NEW TAB( TO FN SPC( THEN AT NOT STEP + - * / "
 "^ AND OR > = < SGN INT ABS USR FRE SCRN( PDL POS SQR RND LOG EXP COS SIN TAN ATN PEEK LEN STR$ VAL ASC CHR$ LEFT$ RIGHT$ MID$").split()
img = open(sys.argv[1], 'rb').read()
sec = lambda t, s: img[(t*16+s)*256:(t*16+s+1)*256]
def files():
    v = sec(17, 0); t, s = v[1], v[2]; seen = set()
    while (t or s) and (t, s) not in seen:
        seen.add((t, s)); c = sec(t, s)
        for i in range(7):
            e = c[11+35*i:11+35*i+35]
            if e[0] in (0, 0xff): continue
            yield bytes(b & 0x7f for b in e[3:33]).decode().rstrip(), e[2], e[0], e[1], e[33] | e[34] << 8
        t, s = c[1], c[2]
def data(t, s):
    out = b''; seen = set()
    while (t or s) and (t, s) not in seen:
        seen.add((t, s)); l = sec(t, s)
        for i in range(12, 256, 2):
            if not (l[i] or l[i+1]): break
            out += sec(l[i], l[i+1])
        t, s = l[1], l[2]
    return out
def basic(d):
    n = d[0] | d[1] << 8; p = 2; out = []
    while p + 4 <= n + 2 and (d[p] or d[p+1]):
        line = d[p+2] | d[p+3] << 8; p += 4; txt = ''
        while p < len(d) and d[p]:
            txt += ' %s ' % TOKENS[d[p]-128] if d[p] >= 128 and d[p]-128 < len(TOKENS) else chr(d[p])
            p += 1
        p += 1; out.append('%d%s' % (line, txt))
    return '\n'.join(out) + '\n'
kinds = {0: 'T', 1: 'I', 2: 'A', 4: 'B'}
for name, typ, t, s, size in files():
    d = data(t, s); k = kinds.get(typ & 0x7f, '?'); note = ''
    if k == 'B' and d: note = 'addr=$%04X len=%d' % (d[0] | d[1] << 8, d[2] | d[3] << 8)
    if k == 'A' and d: note = 'len=%d' % (d[0] | d[1] << 8)
    print('%s%s %3d  %-30s %s' % ('*' if typ & 0x80 else ' ', k, size, name, note))
    if len(sys.argv) > 2:
        os.makedirs(sys.argv[2], exist_ok=True)
        base = os.path.join(sys.argv[2], name.replace('/', '_'))
        open(base, 'wb').write(d[4:4+(d[2] | d[3] << 8)] if k == 'B' else d)
        if k == 'A': open(base+'.bas', 'w').write(basic(d))
