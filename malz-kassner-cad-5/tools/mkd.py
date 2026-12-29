#!/usr/bin/env python3
# mkd.py FILE ... : header, sections and object keywords of a text drawing (.mkd, or Economy's .t4g). A listing, not a full reader.
import re, sys, collections
for f in sys.argv[1:]:
    lines = open(f, 'rb').read().decode('cp1252', 'replace').splitlines()
    print(f, '|', lines[0] if lines else '(empty)')
    sec, stat = None, collections.OrderedDict()
    for l in lines[1:]:
        m = re.fullmatch(r'=([A-Z0-9_ ]+)=;', l)
        if m:
            sec = None if m[1] == 'END' else m[1]
            if sec: stat.setdefault(sec, collections.Counter())
        elif sec and l.startswith('|'):
            stat[sec][l.split(',')[0].split(';')[0]] += 1
    for s, c in stat.items():
        print('  ', s, ' '.join(f'{k}x{v}' for k, v in c.most_common()))
