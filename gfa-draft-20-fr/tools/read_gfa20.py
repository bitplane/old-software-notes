#!/usr/bin/env python3
"""Reader for drawings (no extension) and .SYM files of GFA Draft 2.0 (Atari ST). usage: read_gfa20.py FILE..."""
import struct, sys
UNIT = 48.0   # units per millimetre; origin at the bottom left of the start view
STYLE = {0: 'solid', 1: 'dash2', 2: 'dash3', 3: 'dashdot'}

def words_of(data):
    return struct.unpack('>%dH' % (len(data) // 2), data[:len(data) // 2 * 2])

def records(data, pending=False):
    """The records in use. With pending=True, also those between the first count and the second."""
    words = words_of(data)
    recs = [words[i:i + 3] for i in range(0, len(words) - 2, 3)]
    if recs and recs[0][0] == 0:                                    # drawing: 0, words in use, second count
        n = max(recs[0][1], recs[0][2]) if pending else recs[0][1]
        return recs[1:n // 3]
    for i, r in enumerate(recs):                                    # symbol file: group ... code 0000
        if i and r[0] == 0:
            return recs[:i + 1]
    return recs

SIZE = {1: '1/2', 2: '1/3', 3: '1/4', 4: '1', 5: '2', 6: '3', 7: '4'}     # code bits 13-15
TURN = {0: 0, 3: 90, 2: 180, 1: 270}                                      # code bits 10-11

def kind(code):
    """'line' (odd code), 'open' (0004), 'close' (0000), else 'text'."""
    if code & 1:
        return 'line'
    return {4: 'open', 0: 'close'}.get(code, 'text')

def text_fields(code):
    """An even code other than 0000 and 0004 is one character: bits 0-8 twice the character code, 9 second set,
    10-11 turn, 12 mirrored, 13-15 size."""
    return dict(char=bytes([(code & 0x1ff) // 2]).decode('cp437'), set=2 if code & 0x200 else 1,
                turn=TURN[(code >> 10) & 3], mirror=bool(code & 0x1000), size=SIZE.get(code >> 13, '?'))

def mm(v):
    """x and y are signed 16-bit words, 48 to the millimetre"""
    return (v - 0x10000 if v >= 0x8000 else v) / UNIT

def describe(r):
    code, x, y = r
    raw = '%04x %04x %04x  ' % r
    k = kind(code)
    if k in ('open', 'close'):
        return raw + 'group %ss, name chars %r' % (k, struct.pack('>HH', x, y).decode('latin1'))
    xy = '(%.3f, %.3f) mm' % (mm(x), mm(y))
    if k == 'text':
        t = text_fields(code)
        return raw + 'text %r at %s size %s turn %d%s%s' % (t['char'], xy, t['size'], t['turn'],
                     ' mirrored' if t['mirror'] else '', ' set 2' if t['set'] == 2 else '')
    extra = ' high byte %02x' % (code >> 8) if code >> 8 else ''
    return raw + '%s %s %s width %.1f%s' % ('draw' if code & 2 else 'move', xy, STYLE[(code & 0x0f) >> 2],
                                          ((code >> 4) & 15) * 0.3, extra)

if __name__ == '__main__':
    for path in sys.argv[1:]:
        print('==', path.rsplit('/', 1)[-1])
        for r in records(open(path, 'rb').read()):
            print('  ' + describe(r))
