#!/usr/bin/env python3
"""Small reader for Sétra Piste 5 files: piste_read.py FILE...  (.Hap .Hpl .Eap .Epl .APL .PEL .SEM .PIS)"""
import struct, sys, os
def read(p):
    d = open(p, 'rb').read(); ext = os.path.splitext(p)[1].lower()
    if ext in ('.hap', '.hpl'):              # dated history, plain text
        return d.decode('cp1252', 'replace').split('\r\n')
    if ext in ('.eap', '.epl'):              # one fixed-width record per command, 6 chars per word
        t = d.decode('cp1252', 'replace')
        return [' '.join(t[i:i+60].split()) for i in range(0, len(t), 60)]
    if ext in ('.apl', '.pel'):              # one record per axis element
        n = 108 if ext == '.apl' else 130
        out = []
        for i in range(0, len(d) - n + 1, n):
            r = d[i:i+n]
            v = struct.unpack_from('<%dd' % ((n - 16) // 8), r, 16)
            out.append((struct.unpack_from('<H', r)[0], r[2:8].decode('cp1252').strip(), [round(x, 3) for x in v[:6]]))
        return out
    if ext == '.sem':                        # first u32 = number of points; rest only partly known
        return {'points': struct.unpack_from('<I', d)[0], 'bytes': len(d)}
    if ext == '.pis':
        first, last = struct.unpack_from('<HH', d, 4)
        return {'first_profile': first, 'last_profile': last, 'title': d[0x32:0x32+80].decode('cp1252', 'replace').strip()}
    return {'bytes': len(d)}
if __name__ == '__main__':
    for p in sys.argv[1:]:
        print('==', os.path.basename(p)); r = read(p)
        print('\n'.join(map(str, r)) if isinstance(r, list) else r)
