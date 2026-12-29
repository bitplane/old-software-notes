#!/usr/bin/env python3
"""geoPaint (GEOS, C64) document -> PNG.
usage: geopaint2png.py FILE [-n NAME] [-o OUT.png] [--mono]
FILE is a GEOS Convert file (.cvt) or a 35-track .d64 (then -n NAME).  Needs Pillow."""
import argparse
from PIL import Image

PALETTE = [(0,0,0),(255,255,255),(136,57,50),(103,182,189),(139,63,150),(85,160,73),(64,49,141),(191,206,114),
           (139,84,41),(87,66,0),(184,105,98),(80,80,80),(120,120,120),(148,224,137),(120,105,196),(159,159,159)]
SPT = [21]*17 + [19]*7 + [18]*6 + [17]*5

def records_from_d64(d, name):
    def sec(t, s):
        o = (sum(SPT[:t-1]) + s) * 256
        return d[o:o+256]
    def chain(t, s):
        out, seen = b'', set()
        while t and (t, s) not in seen:
            seen.add((t, s)); b = sec(t, s); nt, ns = b[0], b[1]
            out += b[2:] if nt else b[2:ns+1]; t, s = nt, ns
        return out
    t, s = 18, 1
    while t:
        b = sec(t, s)
        for i in range(8):
            e = b[i*32:i*32+32]
            if e[2] and e[5:21].split(b'\xa0')[0].decode('latin1').lower() == name.lower():
                if e[23] != 1: raise SystemExit('not a VLIR file')
                idx = sec(e[3], e[4])
                return [chain(idx[2+2*r], idx[3+2*r]) if idx[2+2*r] else b'' for r in range(127)]
        t, s = b[0], b[1]
    raise SystemExit('file not found on the disk')

def records_from_cvt(d):
    # 254 bytes directory entry, 254 bytes info block, 254 bytes record table, then the records
    if b'formatted GEOS file' not in d[:254]: raise SystemExit('not a GEOS Convert file')
    table, pos, out = d[508:762], 762, []
    for r in range(127):
        nsec, last = table[2*r], table[2*r+1]
        if nsec == 0:
            out.append(b''); continue
        size = (nsec-1)*254 + last - 1
        out.append(d[pos:pos+size]); pos += nsec*254
    return out

def unpack(rec):
    out, i = bytearray(), 0
    while i < len(rec):
        c = rec[i]; i += 1
        if c == 0: break
        if c < 64:    out += rec[i:i+c]; i += c                 # c literal bytes
        elif c < 128: out += rec[i:i+8] * (c-64); i += 8        # 8-byte card, c-64 times
        else:         out += rec[i:i+1] * (c-128); i += 1       # one byte, c-128 times
    return bytes(out)

def render(records, mono=False):
    img = Image.new('RGB', (640, 720), 'white'); px = img.load()
    for n in range(45):
        if not records[n]: continue
        u = unpack(records[n]).ljust(1448, b'\0')
        for half in range(2):
            top = n*16 + half*8
            bits = u[half*640:(half+1)*640]
            cols = u[1288 + half*80 : 1288 + (half+1)*80]
            for card in range(80):
                fg, bg = cols[card] >> 4, cols[card] & 15
                ink, paper = ((0,0,0), (255,255,255)) if mono else (PALETTE[fg], PALETTE[bg])
                for row in range(8):
                    b = bits[card*8 + row]
                    for x in range(8):
                        px[card*8+x, top+row] = ink if b & (128 >> x) else paper
    return img

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('-n', '--name'); ap.add_argument('-o', '--out'); ap.add_argument('--mono', action='store_true')
    a = ap.parse_args()
    data = open(a.file, 'rb').read()
    recs = records_from_cvt(data) if b'formatted GEOS file' in data[:254] else records_from_d64(data, a.name)
    out = a.out or (a.name or a.file.rsplit('/', 1)[-1].rsplit('.', 1)[0]) + '.png'
    render(recs, a.mono).save(out); print(out)
