#!/usr/bin/env python3
"""List or extract files of a ProDOS disk image (.po, .2mg, or 5.25in .do/.dsk).
usage: prodos.py IMAGE [OUTDIR]     with OUTDIR, every file is written there as NAME#TTAAAA (type, aux type)."""
import sys, struct, os, datetime

def blocks(path):
    d = open(path, 'rb').read()
    if d[:4] == b'2IMG':
        off, ln = struct.unpack('<II', d[24:32])
        d = d[off:off + (ln or len(d) - off)]
    if len(d) == 143360 and path.lower().endswith(('.do', '.dsk')):      # DOS sector order -> ProDOS order
        sk = [0, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 15]
        out = bytearray()
        for t in range(35):
            for s in range(16):
                p = sk[s]; out += d[t*4096 + p*256:t*4096 + p*256 + 256]
        d = bytes(out)
    return d

def blk(d, n): return d[n*512:n*512 + 512]

def pointers(b): return [b[i] | b[i+256] << 8 for i in range(256)]

def read(d, st, key, eof):
    if st == 1: data = blk(d, key)
    elif st == 2: data = b''.join(blk(d, p) if p else bytes(512) for p in pointers(blk(d, key))[:(eof+511)//512])
    elif st == 3:
        data = b''
        for ip in pointers(blk(d, key))[:(eof + 131071)//131072]:
            data += b''.join(blk(d, p) if p else bytes(512) for p in (pointers(blk(d, ip)) if ip else [0]*256))
    else: return None
    return data[:eof]

def when(v):
    date, tm = struct.unpack('<HH', v)
    if not date: return '-'
    y = date >> 9
    return '%d-%02d-%02d %02d:%02d' % (y + (1900 if y >= 40 else 2000), date >> 5 & 15, date & 31, tm >> 8, tm & 63)

def walk(d, key, prefix=''):
    n, first = key, True
    while n:
        b = blk(d, n)
        for i in range(13):
            e = b[4 + i*39: 4 + i*39 + 39]
            if len(e) < 39 or e[0] == 0: continue
            st, ln = e[0] >> 4, e[0] & 15
            name = e[1:1+ln].decode('ascii', 'replace')
            if st >= 0xE: continue
            ftype, key2, used = e[16], struct.unpack('<H', e[17:19])[0], struct.unpack('<H', e[19:21])[0]
            eof = int.from_bytes(e[21:24], 'little'); aux = struct.unpack('<H', e[31:33])[0]
            if st == 0xD:
                yield prefix + name + '/', ftype, aux, 0, when(e[33:37]), None
                yield from walk(d, key2, prefix + name + '/')
            elif st == 5:                                    # GS/OS forked file
                k = blk(d, key2)
                for off, suf in ((0, ''), (256, '.rsrc')):
                    fst, fkey = k[off], struct.unpack('<H', k[off+1:off+3])[0]
                    feof = int.from_bytes(k[off+5:off+8], 'little')
                    yield prefix + name + suf, ftype, aux, feof, when(e[33:37]), read(d, fst, fkey, feof)
            else:
                yield prefix + name, ftype, aux, eof, when(e[33:37]), read(d, st, key2, eof)
        n = struct.unpack('<H', b[2:4])[0]

def main():
    d = blocks(sys.argv[1]); h = blk(d, 2)
    ln = h[4] & 15
    if h[4] >> 4 != 0xF: print('no ProDOS volume header; boot bytes', d[:16].hex()); return
    bm, total = struct.unpack('<HH', h[0x27:0x2b])
    bits = d[bm*512:bm*512 + total//8 + 1]
    free = sum(bin(x).count('1') for x in bits[:total//8])
    print('/%s  blocks=%d free=%d' % (h[5:5+ln].decode(), total, free))
    for name, ftype, aux, eof, mod, data in walk(d, 2):
        print('  %-36s $%02X aux=$%04X %7d  %s' % (name, ftype, aux, eof, mod))
        if len(sys.argv) > 2 and data is not None:
            p = os.path.join(sys.argv[2], name.replace('..', '_'))
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open('%s#%02X%04X' % (p, ftype, aux), 'wb').write(data)
if __name__ == '__main__': main()
