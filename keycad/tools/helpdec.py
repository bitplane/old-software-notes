#!/usr/bin/env python3
"""helpdec.py KEYCAD.HLP > help.txt : the help text has bit 7 set on a letter standing for "space, then this letter"."""
import re, sys
d = open(sys.argv[1], 'rb').read()
# keep real box drawing (runs, F-key boxes); clear bit 7 elsewhere
keep = set()
for m in re.finditer(rb'\xc4{4,}|\xcd{4,}|[\xc9\xbb\xc8\xbc\xda\xbf\xc0\xd9]\xcd{2,}|[\xb3\xba](?=F\d|Shift|Ctrl|Alt)|(?<=F\d  )[\xb3\xba]|\xae|\xaf', d):
    keep.update(range(*m.span()))
o = b"".join(bytes([c]) if c < 0x80 or i in keep else bytes([32, c & 0x7f]) for i, c in enumerate(d))
t = o.decode('cp437').replace('\r', '')
t = re.sub(r'[ \t]+\n', '\n', t)
print(re.sub(r'\n{3,}', '\n\n', t))
