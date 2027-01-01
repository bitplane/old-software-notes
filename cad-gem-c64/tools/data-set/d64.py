import sys
def sec(t): return 21 if t <= 17 else 19 if t <= 24 else 18 if t <= 30 else 17
def off(t, s): return (sum(sec(i) for i in range(1, t)) + s) * 256
def files(path):
    d = open(path, 'rb').read(); out = []; t, s = 18, 1; seen = set()
    while t and (t, s) not in seen:
        seen.add((t, s)); b = d[off(t, s):off(t, s)+256]
        for i in range(8):
            e = b[i*32:i*32+32]
            if e[2] == 0: continue
            name = e[5:21].rstrip(b'\xa0'); ft, fs = e[3], e[4]; data = b''; chain = set()
            while ft and (ft, fs) not in chain:
                chain.add((ft, fs)); x = d[off(ft, fs):off(ft, fs)+256]
                data += x[2:256] if x[0] else x[2:x[1]+1]; ft, fs = x[0], x[1]
            out.append((e[2], name, data))
        t, s = b[0], b[1]
    return out
if __name__ == '__main__':
    fl = files(sys.argv[1])
    for ty, n, data in fl: print(hex(ty), n, len(data))
    if len(sys.argv) > 2:
        assert len(fl) == 1 and fl[0][0] == 0x81, fl
        open(sys.argv[2], 'wb').write(fl[0][2]); print(fl[0][2].replace(b'\r', b'|').decode('latin1'))
