#!/usr/bin/env python3
"""Read a Home Designer 2.4 drawing or library file (a SEQ file taken off the disk with c1541).

The file is text written with BASIC PRINT#: every field ends with CR, numbers carry a leading
space or minus sign and a trailing space.  Layout: ../format.md"""
import sys


class Fields:
    def __init__(self, data):
        self.f = data.split(b'\r')
        if self.f and self.f[-1] == b'':
            self.f.pop()                       # the CR that ends the last field
        self.i = 0

    def raw(self):
        if self.i >= len(self.f):
            raise ValueError('file ends early')
        self.i += 1
        return self.f[self.i - 1]

    def num(self):
        s = self.raw().decode('latin1').strip()
        return int(s) if '.' not in s and 'e' not in s.lower() else float(s)

    def gap(self):                              # an empty field
        s = self.raw()
        if s.strip():
            raise ValueError('field %d: expected an empty field, got %r' % (self.i - 1, s))

    def skip_gap(self):
        if self.i < len(self.f) and self.f[self.i] == b'':
            self.i += 1

    def left(self):
        return len(self.f) - self.i


def petscii(b):
    """Upper case / graphics set, as the program shows it.  Graphic characters come out as {xx}."""
    return ''.join(chr(c) if 32 <= c <= 93 else '{%02x}' % c for c in b)


def read(path):
    r = Fields(open(path, 'rb').read())
    flags = r.num()
    out = []
    for bit, kind in ((1, 'line'), (2, 'circle'), (4, 'text')):
        if not flags & bit:
            continue
        counts = [r.num() for _ in range(5)]    # per layer 1-5: entities + 1
        r.skip_gap()
        for layer, n in enumerate(counts, 1):
            for _ in range(n - 1):
                if kind == 'line':
                    x1, y1, x2, y2 = [r.num() / 1000 for _ in range(4)]
                    out.append(dict(kind='line', layer=layer, x1=x1, y1=y1, x2=x2, y2=y2))
                elif kind == 'circle':
                    x, y, a, b = [r.num() / 1000 for _ in range(4)]
                    r.gap()
                    start, stop, rot = [r.num() / 1000 for _ in range(3)]
                    sides = r.num()
                    r.skip_gap()
                    out.append(dict(kind='circle', layer=layer, x=x, y=y, a=a, b=b,
                                    start_rad=start, stop_rad=stop, rot_rad=rot, sides=sides))
                else:
                    x, y, font = r.num() / 1000, r.num() / 1000, r.num()
                    r.gap()
                    height, width, angle = r.num() / 1000, r.num() / 1000, r.num()
                    text = petscii(r.raw())
                    r.skip_gap()
                    out.append(dict(kind='text', layer=layer, x=x, y=y, font=font, height_in=height,
                                    width_in=width, angle=angle, text=text))
    if flags & ~7:
        raise ValueError('unknown flags %d' % flags)
    if r.left():
        raise ValueError('%d fields left over' % r.left())
    return flags, out


if __name__ == '__main__':
    for p in sys.argv[1:]:
        flags, ents = read(p)
        print(p, 'flags', flags)
        for e in ents:
            print('  ', e)
