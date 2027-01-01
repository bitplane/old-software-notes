#!/usr/bin/env python3
"""Reader for Madori Windows .MDW plans.  Usage: python3 -I readmdw.py [--bmp DIR] FILE...
--bmp: the program's folder, to report each part's size from its NNN_20.bmp."""
import os, struct, sys

def read(path):
    lines = open(path, 'rb').read().decode('cp932').split('\r\n')
    plan = {'comment': lines[0], 'header': lines[1:10], 'parts': [], 'deleted': [], 'empty': {}}
    for line in lines[10:]:
        if not line.strip():
            continue
        slot, part, x, y, prefix, text = line.split(',', 5)
        x, y, slot = int(x), int(y), int(slot)
        number = int(part) if part.strip() else 0
        # no part number, number 0, or parked far away: nothing is drawn
        if number == 0 or (x, y) in ((10000, 10000), (20000, 20000)):
            key = (part.strip(), x, y)
            plan['empty'][key] = plan['empty'].get(key, 0) + 1
            if prefix or text:      # deleted with the scissors (or in an older version): still readable
                plan['deleted'].append(dict(slot=slot, part=number, x=x, y=y, prefix=prefix, text=text))
            continue
        plan['parts'].append(dict(slot=slot, part=number, x=x, y=y, prefix=prefix, text=text))
    plan['slots'] = sum(1 for l in lines[10:] if l.strip())
    return plan

def size(folder, part):
    # room pictures are NNN_20.bmp; photograph n is stored as part 1000+n, picture phNNN_20.bmp
    name = 'ph%03d_20.bmp' % (part - 1000) if part >= 1000 and part != 999 else '%03d_20.bmp' % part
    p = os.path.join(folder, name)
    if not os.path.exists(p):
        return ''
    w, h = struct.unpack('<ii', open(p, 'rb').read(26)[18:26])
    return '%dx%d px' % (w, abs(h))

if __name__ == '__main__':
    args, bmp = sys.argv[1:], None
    if args[:1] == ['--bmp']:
        bmp, args = args[1], args[2:]
    for f in args:
        p = read(f)
        print('%s: "%s" header=%s slots=%d' % (os.path.basename(f), p['comment'], ','.join(p['header']), p['slots']))
        for o in p['parts']:
            print('  #%-2d part %-3d at %5d,%5d %s %s' % (o['slot'], o['part'], o['x'], o['y'], size(bmp, o['part']) if bmp else '', o['text']))
        for o in p['deleted']:
            print('  #%-2d deleted (was %s) %s' % (o['slot'], o['prefix'] or o['part'], o['text']))
