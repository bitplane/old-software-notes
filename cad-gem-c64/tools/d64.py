# d64.py DISK [OUTDIR]: list a 1541 image and copy its SEQ/PRG files out (names printed as their bytes)
import sys, os
d = open(sys.argv[1], 'rb').read()
def sec(t, s):
    n = sum(21 if i <= 17 else 19 if i <= 24 else 18 if i <= 30 else 17 for i in range(1, t))
    return d[(n + s) * 256:(n + s + 1) * 256]
t, s = 18, 1
while t:
    b = sec(t, s)
    for i in range(0, 256, 32):
        e = b[i:i + 32]
        if e[2] == 0: continue
        name = e[5:21].rstrip(b'\xa0'); ft, fs, out = e[3], e[4], b''
        while ft:
            x = sec(ft, fs); ft, fs = x[0], x[1]
            out += x[2:] if ft else x[2:fs + 1]
        print(hex(e[2]), name, len(out))
        if len(sys.argv) > 2:
            open(os.path.join(sys.argv[2], name.decode('latin1').strip('\x01.').lower().replace('/', '_')), 'wb').write(out)
    t, s = b[0], b[1]
