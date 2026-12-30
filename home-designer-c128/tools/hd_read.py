#!/usr/bin/env python3
"""Read a Home Designer 2.4 drawing (SEQ file taken off the disk with c1541)."""
import sys
def read(path):
    raw = open(path, 'rb').read().split(b'\r')
    f = [x.decode('latin1').strip() for x in raw]
    f = [x for x in f if x]                      # empty fields are separators
    pos = [0]
    def take(n):
        a = [int(x) for x in f[pos[0]:pos[0]+n]]
        if len(a) != n: raise ValueError('file ends early')
        pos[0] += n
        return a
    flags = take(1)[0]
    out = []
    for bit, kind, size in ((1, 'line', 4), (2, 'circle', 8)):
        if flags & bit:
            next_index = take(5)                 # per layer 1-5: entities + 1
            for layer, n in enumerate(next_index, 1):
                for _ in range(n - 1):
                    v = take(size)
                    if kind == 'line':
                        out.append(dict(kind=kind, layer=layer, x1=v[0]/1000, y1=v[1]/1000, x2=v[2]/1000, y2=v[3]/1000))
                    else:
                        out.append(dict(kind=kind, layer=layer, x=v[0]/1000, y=v[1]/1000, a=v[2]/1000, b=v[3]/1000,
                                        start_rad=v[4]/1000, stop_rad=v[5]/1000, step_rad=v[6]/1000, sides=v[7]))
    if flags & ~3: raise ValueError('flags %d: text section not decoded' % flags)
    if pos[0] != len(f): raise ValueError('%d fields left over' % (len(f) - pos[0]))
    return flags, out
if __name__ == '__main__':
    for p in sys.argv[1:]:
        flags, ents = read(p)
        print(p, 'flags', flags)
        for e in ents: print('  ', e)
