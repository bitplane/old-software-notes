#!/usr/bin/env python3
"""Plain text of a WinHelp 3.x/4 file: one block per topic, title first. usage: hlp.py FILE.HLP [list]"""
import sys, struct

def lz77(src):
    out = bytearray(); i = 0; n = len(src)
    while i < n:
        bits = src[i]; i += 1
        for b in range(8):
            if i >= n: break
            if bits & (1 << b):
                w = src[i] | src[i+1] << 8; i += 2
                ln = (w >> 12) + 3; pos = (w & 0xfff) + 1
                for _ in range(ln): out.append(out[-pos])
            else:
                out.append(src[i]); i += 1
    return bytes(out)

def directory(d):
    dirstart = struct.unpack_from('<I', d, 4)[0]
    p = dirstart + 9                       # file header
    magic, flags, psize = struct.unpack_from('<HHH', d, p)
    root, neg, total, levels, entries = struct.unpack_from('<hhhhi', d, p + 26)
    pages = p + 38
    page = root
    for _ in range(levels - 1):
        page = struct.unpack_from('<h', d, pages + page * psize + 4)[0]
    files = {}
    while page != -1:
        o = pages + page * psize
        _, n, prev, nxt = struct.unpack_from('<Hhhh', d, o); o += 8
        for _ in range(n):
            e = d.index(b'\0', o); name = d[o:e].decode('latin1'); o = e + 1
            off = struct.unpack_from('<I', d, o)[0]; o += 4
            res, used = struct.unpack_from('<II', d, off)
            files[name] = d[off + 9: off + 9 + used]
        page = nxt
    return files

def cint(buf, p):            # compressed long / short
    v = struct.unpack_from('<H', buf, p)[0]
    if v & 1: return (struct.unpack_from('<I', buf, p)[0] >> 1) - 0x40000000, p + 4
    return (v >> 1) - 0x4000, p + 2

def phrases(files, minor):
    if '|PhrIndex' in files: raise SystemExit('Hall phrase compression: not handled')
    if '|Phrases' not in files: return []
    d = files['|Phrases']
    n = struct.unpack_from('<H', d, 0)[0]
    base = 4
    if minor > 16:
        dsize = struct.unpack_from('<I', d, 4)[0]; base = 8
    offs = struct.unpack_from('<%dH' % (n + 1), d, base)
    tab = base + 2 * (n + 1)
    blob = d[tab:]
    if minor > 16: blob = lz77(blob)
    return [blob[offs[i] - offs[0]:offs[i+1] - offs[0]] for i in range(n)]

def expand(s, ph):
    out = bytearray(); i = 0
    while i < len(s):
        c = s[i]
        if 0 < c < 16:
            k = 256 * (c - 1) + s[i+1]; i += 2
            out += ph[k // 2]
            if k & 1: out += b' '
        else:
            out.append(c); i += 1
    return bytes(out)

def topics(path):
    d = open(path, 'rb').read()
    files = directory(d)
    sysf = files['|SYSTEM']
    _, minor = struct.unpack_from('<HH', sysf, 0)[0:2] if False else (0, struct.unpack_from('<H', sysf, 2)[0])
    flags = struct.unpack_from('<H', sysf, 10)[0]
    comp = minor > 16 and flags in (4, 8)
    bsize = 2048 if minor > 16 and flags == 8 else (2048 if minor <= 16 else 4096)
    ph = phrases(files, minor)
    t = files['|TOPIC']
    stream = bytearray(); starts = []
    for o in range(0, len(t), bsize):
        blk = t[o + 12:o + bsize]
        starts.append(len(stream))
        stream += lz77(blk) if comp else blk
    def place(pos):                       # TopicPos -> offset in the joined blocks
        k, off = divmod(pos - 12, 16384 if minor > 16 else bsize)
        return starts[k] + off if 0 <= k < len(starts) else len(stream)
    out = []; p = place(struct.unpack_from('<i', t, 4)[0]); seen = set()
    while p + 21 <= len(stream) and p not in seen:
        seen.add(p)
        bs, dl2, prv, nxt, dl1, rt = struct.unpack_from('<iiiiiB', stream, p)
        if bs < 21 or dl1 < 21: break
        d2 = bytes(stream[p + dl1:p + bs])
        if ph and dl2 > bs - dl1:
            try: d2 = expand(d2, ph)
            except IndexError: sys.stderr.write("bad record %d %d %d %d %d\n" % (p, bs, dl2, dl1, rt))
        s = d2[:max(dl2, 0)].decode('cp1252', 'replace')
        if rt == 2:
            out.append([s.split('\0')[0], []])
        elif rt in (1, 0x20, 0x23) and out:
            txt = ' '.join(x for x in s.split('\0') if x.strip())
            if txt: out[-1][1].append(txt)
        if nxt == -1: break
        p = place(nxt) if minor > 16 else p + bs
    return out

if __name__ == '__main__':
    tp = topics(sys.argv[1])
    for i, (title, paras) in enumerate(tp):
        if len(sys.argv) > 2: print(i, title, sum(map(len, paras)))
        else:
            print('\n## [%d] %s' % (i, title)); print('\n'.join(paras))
