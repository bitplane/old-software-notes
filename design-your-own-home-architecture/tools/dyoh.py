#!/usr/bin/env python3
"""Reader for Design Your Own Home: Architecture drawings (ProDOS type $C5, aux $C000).
usage: dyoh.py [-v] FILE...   prints the palette, page size and the QuickDraw II picture opcodes of every object.
Understood: header words, palette, and the picture inside each object. Not yet decoded: the object records
around the pictures (memory handles, bounds, flags). See format.md."""
import sys, struct
FIXED = {0x00: 0, 0x02: 32, 0x04: 2, 0x05: 2, 0x07: 4, 0x08: 2, 0x09: 32, 0x0A: 32, 0x0B: 4, 0x0C: 4, 0x0D: 2, 0x0E: 2, 0x0F: 2,
         0x20: 8, 0x21: 4, 0x22: 6, 0x23: 2}
NAMES = {0x02: 'BkPat', 0x03: 'TxFont', 0x04: 'TxFace', 0x05: 'TxMode', 0x07: 'PnSize', 0x08: 'PnMode', 0x09: 'PnPat',
         0x0A: 'FillPat', 0x0B: 'OvSize', 0x0D: 'TxSize', 0x0E: 'FgColor', 0x0F: 'BkColor', 0x20: 'Line', 0x21: 'LineFrom', 0x22: 'ShortLine',
         0x23: 'ShortLineFrom', 0xA0: 'ShortComment', 0xA1: 'LongComment', 0x28: 'LongText', 0x29: 'DHText', 0x2A: 'DVText', 0x2B: 'DHDVText'}
for base, shape in ((0x30, 'Rect'), (0x40, 'RRect'), (0x50, 'Oval'), (0x60, 'Arc'), (0x70, 'Poly')):
    for i, verb in enumerate(('frame', 'paint', 'erase', 'invert', 'fill')):
        NAMES[base+i] = verb + shape
        NAMES[base+8+i] = verb + 'Same' + shape
MARK = bytes.fromhex('118201000a00')                  # version $82, then ClipRgn of 10 bytes

def words(b): return list(struct.unpack('<%dh' % (len(b)//2), b[:len(b)//2*2]))
def pat(b): return 'colour %X' % (b[0] & 15) if len(set(b)) == 1 and b[0] >> 4 == b[0] & 15 else b.hex()

def opcodes(d, p, end):
    while p + 2 <= min(end, len(d)):
        start, op = p, struct.unpack('<H', d[p:p+2])[0]; p += 2
        if op in (0x0000, 0x00FF): return                  # the picture's buffer is zero after its last opcode
        if op in (0x28, 0x29, 0x2A, 0x2B):
            head = {0x28: 4, 0x29: 1, 0x2A: 1, 0x2B: 2}[op]
            n = d[p+head]; arg = (list(d[p:p+head]) if op != 0x28 else words(d[p:p+4]), d[p+head+1:p+head+1+n].decode('mac_roman'))
            p += head + 1 + n                  # no padding after the string
        elif op in (0x01,) or 0x70 <= op <= 0x74 or 0x80 <= op <= 0x84:
            n = struct.unpack('<H', d[p:p+2])[0]; arg = words(d[p+2:p+n]); p += n
        elif op == 0x03: arg = d[p:p+4].hex(); p += 4
        elif op == 0xA0: arg = words(d[p:p+2]); p += 2                       # ShortComment
        elif op == 0xA1:                                                     # LongComment: kind, size, data
            kind, n = struct.unpack('<hH', d[p:p+4]); arg = [kind, d[p+4:p+4+n].hex()]; p += 4 + n + (n & 1)
        elif 0x30 <= op <= 0x5C: n = 0 if op & 8 else 8; arg = words(d[p:p+n]); p += n
        elif 0x60 <= op <= 0x6C: n = 4 if op & 8 else 12; arg = words(d[p:p+n]); p += n
        elif op in FIXED:
            b = d[p:p+FIXED[op]]; p += FIXED[op]
            if op in (0x02, 0x09, 0x0A): arg = pat(b)
            elif op == 0x22: arg = words(b[:4]) + list(struct.unpack('bb', b[4:6]))
            elif op == 0x23: arg = list(struct.unpack('bb', b))
            else: arg = words(b)
        else:
            yield start, 'unknown $%04X: stopped' % op, d[start:start+16].hex(); return
        yield start, NAMES.get(op, 'ClipRgn' if op == 1 else '$%04X' % op), arg

def main():
    verbose = '-v' in sys.argv
    for path in [a for a in sys.argv[1:] if a != '-v']:
        d = open(path, 'rb').read()
        print('==', path.split('/')[-1], len(d), 'bytes')
        print('  palette $0RGB:', ' '.join('%03X' % struct.unpack('<H', d[i:i+2])[0] for i in range(0x1E, 0x3E, 2)))
        h, w = struct.unpack('<HH', d[0x4A:0x4E]); print('  page %d x %d pixels (width x height)' % (w, h))
        at = 0
        while True:
            at = d.find(MARK, at)
            if at < 0: break
            size = struct.unpack('<I', d[at-14:at-10])[0]       # length of the picture, which starts 10 bytes before $82
            end = at - 10 + size
            print('  picture at $%03X, %d bytes' % (at - 10, size))
            for p, name, arg in opcodes(d, at + 2, end):
                if verbose or name not in ('ClipRgn', 'PnPat', 'BkPat', 'PnMode', 'TxMode', 'TxFace', 'TxFont', 'TxSize', 'FgColor', 'BkColor'):
                    print('    $%03X %-16s %s' % (p, name, arg))
            at += len(MARK)
if __name__ == '__main__': main()
