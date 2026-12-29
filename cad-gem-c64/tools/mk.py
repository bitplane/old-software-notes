# mk.py DISK: turn the placeholder first letter Q of directory names into the byte $01 that CAD GEM puts there
import sys
p = sys.argv[1]; d = open(p, 'rb').read()
for n in (b'QBOXZ30', b'QBOX', b'QBOXZ', b'QTWO'): d = d.replace(n + b'\xa0', b'\x01' + n[1:] + b'\xa0')
open(p, 'wb').write(d)
