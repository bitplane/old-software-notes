#!/usr/bin/env python3
"""Reader for drawings (no extension) and .SYM files of GFA Draft 2.0 (Atari ST). usage: read_gfa20.py FILE..."""
import struct, sys
UNIT = 48.0   # units per millimetre; origin at the bottom left of the start view
STYLE = {0: 'solid', 1: 'dash2', 2: 'dash3', 3: 'dashdot'}

def records(data):
    words = struct.unpack('>%dH' % (len(data) // 2), data[:len(data) // 2 * 2])
    recs = [words[i:i + 3] for i in range(0, len(words) - 2, 3)]
    if recs and recs[0][0] == 0:                                    # drawing: header 0, words in use, a second count
        return recs[1:recs[0][1] // 3]
    for i, r in enumerate(recs):                                    # symbol file: one group, ends at code 0000
        if r[0] == 0:
            return recs[:i + 1]
    return recs

def describe(r):
    code, x, y = r
    raw = '%04x %04x %04x  ' % r
    low = code & 0x0f
    if code == 0x0004:
        return raw + 'group opens, name chars %r' % struct.pack('>HH', x, y).decode('latin1')
    if code == 0x0000:
        return raw + 'group closes, name chars %r' % struct.pack('>HH', x, y).decode('latin1')
    xy = '(%.3f, %.3f) mm' % (x / UNIT, y / UNIT)
    if code & 0x8000:      # one character: low byte is twice the code; high byte 80 = plain, ac = turned 90 and size 2
        return raw + 'text %r at %s, size/turn byte %02x' % (bytes([(code & 0xff) // 2]).decode('cp437'), xy, code >> 8)
    if low in (1, 3, 5, 7, 9, 11, 13, 15):
        kind = 'draw' if low & 2 else 'move'
        return raw + '%s %s %s width %.1f' % (kind, xy, STYLE[(low - 1) // 4], ((code >> 4) & 15) * 0.3)
    return raw + 'other code %04x at %s' % (code, xy)

if __name__ == '__main__':
    for path in sys.argv[1:]:
        print('==', path.rsplit('/', 1)[-1])
        for r in records(open(path, 'rb').read()):
            print('  ' + describe(r))
