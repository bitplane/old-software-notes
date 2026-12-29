#!/usr/bin/env python3
"""tape2cdt.py REC.wav OUT.cdt OUTDIR : decode a recorded Amstrad CPC tape (firmware format) to files and a CDT."""
import sys, wave, array, struct
w = wave.open(sys.argv[1]); rate = w.getframerate(); sw = w.getsampwidth(); ch = w.getnchannels()
a = array.array({1:'B',2:'h',4:'i'}[sw], w.readframes(w.getnframes()))[::ch]
if sw == 1: a = array.array('h', (x-128 for x in a))
def crc(d):
    c = 0xFFFF
    for b in d:
        c ^= b << 8
        for _ in range(8): c = ((c << 1) ^ 0x1021 if c & 0x8000 else c << 1) & 0xFFFF
    return c ^ 0xFFFF
def decode(sign):
    edges = []; prev = False
    for i, x in enumerate(a):
        s = x*sign > 0
        if s and not prev: edges.append(i)
        prev = s
    cyc = [(edges[i+1]-edges[i])/rate*1e6 for i in range(len(edges)-1)]
    runs, cur = [], []
    for c in cyc:
        if c > 2500:
            if len(cur) > 100: runs.append(cur)
            cur = []
        else: cur.append(1 if c > 1000 else 0)
    if len(cur) > 100: runs.append(cur)
    blocks = []
    for bits in runs:
        i = bits.index(0, 50) + 1            # sync bit after the leader of ones
        by = bytes(int(''.join(map(str, bits[j:j+8])), 2) for j in range(i, len(bits)-7, 8))
        good = [crc(by[p:p+256]) == int.from_bytes(by[p+256:p+258], 'big') for p in range(1, len(by)-257, 258)]
        blocks.append((i-1, by, good))
    return blocks
blocks = max((decode(s) for s in (1, -1)), key=lambda b: sum(sum(g) for _, _, g in b))
out = bytearray(b'ZXTape!\x1a\x01\x0a\x20' + struct.pack('<H', 5000)); files = {}; name = None
for k, (lead, by, good) in enumerate(blocks):
    n = 1 + 258*len(good) + 4; raw = by[:n].ljust(n, b'\xff')
    body = b''.join(raw[1+258*j:257+258*j] for j in range(len(good)))
    print('block', k, 'sync %02X' % raw[0], 'leader', lead, 'bytes', len(raw), 'crc', 'ok' if good and all(good) else good)
    if raw[0] == 0x2C:
        name = body[:16].rstrip(b'\0').decode('latin1'); ln = int.from_bytes(body[19:21], 'little')
        print('  header', repr(name), 'block', body[16], 'last', body[17], 'type', body[18], 'len', ln, 'load %04X' % int.from_bytes(body[21:23], 'little'), 'total', int.from_bytes(body[24:26], 'little'))
    elif name is not None:
        files[name] = files.get(name, b'') + body[:ln]
    # CDT turbo block: pilot, sync1, sync2, zero, one (T-states at 3.5 MHz), pilot pulses, used bits, pause ms
    out += b'\x11' + struct.pack('<HHHHHHBH', 2333, 1166, 1166, 1166, 2333, lead*2, 8, 2000) + len(raw).to_bytes(3, 'little') + raw
open(sys.argv[2], 'wb').write(out)
for n, d in files.items():
    open(sys.argv[3] + '/' + n, 'wb').write(d); print('file', n, len(d))
