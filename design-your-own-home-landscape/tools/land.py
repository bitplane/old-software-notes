#!/usr/bin/env python3
"""Reader for Design Your Own Home: Landscape drawings (ProDOS type $C5, aux $C006).
usage: land.py [-v] FILE...   prints palette, page size, header fields and every object record.
-v adds the QuickDraw II picture opcodes of the stored picture. Opcode table taken from the
sister program's reader (dyoh.py); short lines are stored dv,dh. See format.md for what is not understood."""
import sys, struct, re
NAMES_OBJ = 'Window|Picture Window|Door|Porch|Fence section|Storage Shed|Fountain|Apple|European Beech|Birch|Flowering Crabapple|Pink Dogwood|Summer Stars Dogwood|Ginkgo, Autumn Gold|Hawthorn|American Holly|Honey Locust|Japanese Maple|Red Maple|Pin Oak|Eastern Red Bud|Weeping Willow|Ash, male|Catalpa|Atlas Cedar|White Fir|Hemlock|American Linden|Magnolia|Date Palm|Austrian Pine|Plane|Norway Spruce|Sweet Gum|Tulip Tree|English Walnut|Arrowwood|Barberry|Cotoneaster|Forsythia|Honeysuckle|Common Juniper|Rose Of Sharon|Spirea|American Yew|Arborvitae, Oriental|Sawara Cypress|Japanese Holly|Common Lilac|Crape Myrtle|Rhododendron|Pussy Willow|Yew, Irish'.split('|')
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
            elif op == 0x22: arg = words(b[:4]) + list(struct.unpack('bb', b[4:6]))        # start v,h then dv,dh
            elif op == 0x23: arg = list(struct.unpack('bb', b))
            else: arg = words(b)
        else:
            yield start, 'end (next record)', d[start:start+16].hex(); return
        yield start, NAMES.get(op, 'ClipRgn' if op == 1 else '$%04X' % op), arg

HEAD = re.compile(rb'(?=(..[\x00-\x1f\xe0\xe1]\x00)(..[\x00-\x1f\xe0\xe1]\x00)([\x01-\x20]\x00)(..\xe0\x00))', re.S)
TYPES = {1: 'line', 2: 'double line', 3: 'rectangle', 4: 'rounded rectangle', 5: 'oval', 6: 'arc', 7: 'polygon', 11: 'text'}
VIEWS = {0: 'plan', 1: 'back', 2: 'front', 3: 'right end', 4: 'left end', 5: 'finishing tools'}

def records(d):
    """object records, front-most first: next(4) prev(4) type(2) handle(4) 0(4) v1 h1 v2 h2, fill(32), pen(32), fields"""
    last = -100
    for m in HEAD.finditer(d):
        p = m.start()
        if p < 0x150 or p < last + 40 or p + 26 > len(d): continue
        box = struct.unpack('<4h', d[p+18:p+26])
        if any(v < -700 or v > 1500 for v in box): continue
        last = p
        r = d[p:p+196]
        o = {'at': p, 'type': struct.unpack('<H', r[8:10])[0], 'box': box, 'fill': r[26:58], 'pen': r[58:90]}
        if len(r) >= 140:
            o['pw'], o['ph'] = struct.unpack('<HH', r[94:98])
            o['group'] = struct.unpack('<H', r[98:100])[0]
            o['start'], o['sweep'] = struct.unpack('<hh', r[102:106])
            o['filled'], o['lock'] = r[106], r[108]
            if r[116] == 0x80 and r[118] == 0x40:
                o['item'], o['age'] = struct.unpack('<H', r[133:135])[0], struct.unpack('<H', r[137:139])[0]
        if o['type'] == 11 and p + 146 < len(d):
            o['font'] = struct.unpack('<H', d[p+141:p+143])[0]
            o['style'], o['size'] = d[p+143], d[p+144]
            o['text'] = d[p+146:p+146+d[p+145]].decode('mac_roman')
        yield o

def is_wall(o): return o['type'] == 1 and o['fill'] == b'\xff' * 32

def item_name(n):
    if n // 2 >= len(NAMES_OBJ): return '?'
    return NAMES_OBJ[n//2] + (', side view' if n % 2 else '')

def describe(o):
    s = '%-17s v1,h1,v2,h2 = %s' % (TYPES.get(o['type'], 'type %d' % o['type']), o['box'])
    if is_wall(o): return 'house wall        v1,h1,v2,h2 = %s' % (o['box'],)
    if o.get('item', 0xFFFF) < 2 * len(NAMES_OBJ) and o['type'] in (1, 3, 5, 7) and o.get('age', 0) <= 200 and (o['item'] or o.get('age')):
        s += '  item %d %s, age %d' % (o['item'], item_name(o['item']), o['age'])
    s += '  fill %s  pen %s %dx%d' % (pat(o['fill']), pat(o['pen']), o.get('pw', 0), o.get('ph', 0))
    if o.get('filled'): s += '  filled'
    if o.get('lock'): s += '  locked'
    if o.get('group'): s += '  group %d' % o['group']
    if o['type'] == 6: s += '  start %d sweep %d' % (o['start'], o['sweep'])
    if 'text' in o: s += '  font $%04X style %d size %d %r' % (o['font'], o['style'], o['size'], o['text'])
    return s

def header(d):
    w = lambda a: struct.unpack('<H', d[a:a+2])[0]
    return {'scale': '1/16' if w(8) else '1/32', 'view': w(0xA8), 'height_in': w(0xAA), 'slope': w(0x13C), 'right_high': w(0x13E)}

def main():
    verbose = '-v' in sys.argv
    for path in [a for a in sys.argv[1:] if a != '-v']:
        d = open(path, 'rb').read()
        print('==', path.split('/')[-1], len(d), 'bytes')
        print('  palette $0RGB:', ' '.join('%03X' % struct.unpack('<H', d[i:i+2])[0] for i in range(0x1E, 0x3E, 2)))
        h, w = struct.unpack('<HH', d[0x4A:0x4E]); print('  page %d x %d pixels (width x height)' % (w, h))
        hd = header(d)
        print('  scale %s" = 1\'  view %s  house height %d in  slope %d deg%s' % (hd['scale'], VIEWS.get(hd['view'], hd['view']), hd['height_in'], hd['slope'], ', right side high' if hd['right_high'] else ''))
        for o in records(d):
            print('  $%03X %s' % (o['at'], describe(o)))
        at = 0
        while verbose:
            at = d.find(MARK, at)
            if at < 0: break
            print('  picture at $%03X' % at)
            for p, name, arg in opcodes(d, at + 2, len(d)):
                if verbose or name not in ('ClipRgn', 'PnPat', 'BkPat', 'PnMode', 'TxMode', 'TxFace', 'TxFont', 'TxSize', 'FgColor', 'BkColor'):
                    print('    $%03X %-16s %s' % (p, name, arg))
            at += len(MARK)
if __name__ == '__main__': main()
