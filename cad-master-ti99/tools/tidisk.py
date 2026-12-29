#!/usr/bin/env python3
"""List and extract files from a TI-99/4A sector-dump disk image (.dsk).
usage: tidisk.py IMAGE [OUTDIR]"""
import sys, os
def files(img):
    d = open(img, 'rb').read()
    sec = lambda n: d[n*256:(n+1)*256]
    idx = sec(1)
    for i in range(128):
        n = int.from_bytes(idx[2*i:2*i+2], 'big')
        if not n: break
        f = sec(n)
        name = f[0:10].decode('latin1').rstrip()
        flags, recsec = f[12], f[13]
        nsec = int.from_bytes(f[14:16], 'big')
        eof, lrl = f[16], f[17]
        nrec = int.from_bytes(f[18:20], 'little')
        data = b''
        p = 28
        prev = -1
        while p < 256 and f[p:p+3] != b'\0\0\0':
            b0, b1, b2 = f[p:p+3]
            start = ((b1 & 0x0F) << 8) | b0
            last = (b2 << 4) | (b1 >> 4)
            for k in range(last - prev):
                data += sec(start + k)
            prev = last
            p += 3
        yield dict(name=name, flags=flags, recsec=recsec, nsec=nsec, eof=eof, lrl=lrl, nrec=nrec, data=data, fdr=n)
def kind(f):
    if f['flags'] & 1: return 'PROGRAM'
    return ('INT' if f['flags'] & 2 else 'DIS') + '/' + ('VAR' if f['flags'] & 0x80 else 'FIX') + ' %d' % f['lrl']
def records(f):
    d = f['data']
    if f['flags'] & 0x80:
        for s in range(0, len(d), 256):
            sc = d[s:s+256]; p = 0
            while p < 256 and sc[p] != 0xFF:
                n = sc[p]; yield sc[p+1:p+1+n]; p += 1 + n
    else:
        for s in range(0, len(d), 256):
            for k in range(f['recsec']):
                yield d[s+k*f['lrl']:s+(k+1)*f['lrl']]
def body(f):
    d = f['data']
    if f['flags'] & 1 and f['eof']:
        d = d[:len(d)-256+f['eof']]
    return d
if __name__ == '__main__':
    d = open(sys.argv[1], 'rb').read()
    print('volume %r, %d sectors' % (d[:10].decode('latin1'), int.from_bytes(d[10:12], 'big')))
    for f in files(sys.argv[1]):
        print('%-10s %-10s %3d sectors, %d bytes' % (f['name'], kind(f), f['nsec'] + 1, len(body(f))))
        if len(sys.argv) > 2:
            os.makedirs(sys.argv[2], exist_ok=True)
            fn = os.path.join(sys.argv[2], f['name'].replace('/', '_'))
            if kind(f).startswith('PROGRAM'):
                open(fn, 'wb').write(body(f))
            elif kind(f).startswith('DIS'):
                open(fn, 'wb').write(b''.join(r + b'\n' for r in records(f)))
            else:
                open(fn, 'wb').write(body(f))
