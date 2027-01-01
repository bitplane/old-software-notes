#!/usr/bin/env python3
"""Small reader for Sétra Piste 5 files: piste_read.py FILE...  (.dap .dpl .PIS .SEM .typ .APL .PEL .Hap .Hpl .Eap .Epl)
Layouts are in notes/format.md. read(path) returns a dict or list."""
import struct, sys, os

def _d(d, o, n=1): return [round(v, 6) for v in struct.unpack_from('<%dd' % n, d, o)]
def _f(d, o, n=1): return [round(v, 4) for v in struct.unpack_from('<%df' % n, d, o)]
def _at(o, size, i): return o + 128*(i // (128 // size)) + size*(i % (128 // size))   # tables are cut into 128-byte records
def _names(d, o, n): return [d[_at(o, 6, i):_at(o, 6, i)+6].decode('cp1252', 'replace').strip() for i in range(n)]
def _u16(d, o): return struct.unpack_from('<H', d, o)[0]

def read_dap(d):                                   # plan design
    n = [_u16(d, o) for o in (0, 2, 4, 8, 10)]
    return {'points': dict(zip(_names(d, 128, n[0]), [tuple(_d(d, 11904+16*i, 2)) for i in range(n[0])])),
            'bearings_trig_grades': dict(zip(_names(d, 3328, n[1]), [_d(d, 20096+8*i)[0] for i in range(n[1])])),
            'distances': dict(zip(_names(d, 4992, n[2]), [_d(d, 22144+8*i)[0] for i in range(n[2])])),
            'lines_abc': dict(zip(_names(d, 6912, n[3]), [tuple(_d(d, 28288+24*i, 3)) for i in range(n[3])])),
            'circles_x_y_r': dict(zip(_names(d, 8576, n[4]), [tuple(_d(d, 34432+24*i, 3)) for i in range(n[4])]))}

def read_dpl(d):                                   # long profile
    n = [_u16(d, o) for o in (0, 2, 6, 8)]
    return {'points_s_z': dict(zip(_names(d, 128, n[0]), [tuple(_d(d, 9984+16*i, 2)) for i in range(n[0])])),
            'distances': dict(zip(_names(d, 3328, n[1]), [_d(d, 18176+8*i)[0] for i in range(n[1])])),
            'lines_abc': dict(zip(_names(d, 6656, n[2]), [tuple(_d(d, 22272+24*i, 3)) for i in range(n[2])])),
            'parabolas_s_z_r': dict(zip(_names(d, 8320, n[3]), [tuple(_d(d, 28416+24*i, 3)) for i in range(n[3])]))}

def read_pis(d):                                   # cross-section project
    magic, elements, first, count = struct.unpack_from('<4H', d, 0)
    out = {'magic': magic, 'plan_elements': elements, 'first_profile': first, 'profiles': count,
           'title': d[0x32:0x82].decode('cp1252', 'replace').strip(), 'sections': []}
    for i in range((len(d) - 2048) // 2048):
        r = d[2048*(i+1):2048*(i+2)]
        if i >= count: break
        s, x, y, a = _d(r, 2, 4)
        zp, _, left, right = _f(r, 34, 4)
        n = _u16(r, 200)
        sec = {'terrain': _u16(r, 0), 's': s, 'x': x, 'y': y, 'angle_rad': a, 'project_z': zp,
               'superelevation': (left, right)}
        if n:
            ref = _f(r, 202)[0]
            sec['ground_offset_z'] = [(o, round(ref + z, 4)) for o, z in zip(_f(r, 206, n), _f(r, 366, n))]
            sec['existing_carriageway_segments'] = [k for k in range(n - 1) if _u16(r, 526 + 2*k)]
        out['sections'].append(sec)
    return out

def read_sem(d):                                   # terrain points
    n = struct.unpack_from('<I', d, 0)[0]
    pts = []
    for i in range(n):
        b, k = 1100 * (1 + i // 50), i % 50
        pts.append((_d(d, b + 8*k)[0], _d(d, b + 400 + 8*k)[0], _f(d, b + 800 + 4*k)[0]))
    return {'count': n, 'default_search_distance': _f(d, 26)[0], 'min_xyz': _f(d, 30, 3), 'max_xyz': _f(d, 42, 3), 'points': pts}

def read_typ(d):                                   # typical cross-sections: first profile 2304 bytes, +768 each after
    out = []
    for i in range(1 + (len(d) - 2304) // 768):
        p = d[1536+768*i:2304+768*i]
        def g(o): return _f(p, o)[0]
        out.append({'name': p[0:6].decode('cp1252', 'replace').strip(), 'carriageway_L': g(40),
                    'shoulder_L_P': (g(76), g(92)), 'cut_L_P': (g(140), g(188)),
                    'fill_L_P': (g(332), g(364)), 'subbase_E': g(496)})
    return out

def read(p):
    d = open(p, 'rb').read(); ext = os.path.splitext(p)[1].lower()
    if ext in ('.hap', '.hpl'):                    # dated history, plain text
        return d.decode('cp1252', 'replace').split('\r\n')
    if ext in ('.eap', '.epl'):                    # one fixed-width record per command, 6 chars per word
        t = d.decode('cp1252', 'replace')
        return [' '.join(t[i:i+60].split()) for i in range(0, len(t), 60)]
    if ext in ('.apl', '.pel'):                    # one record per axis element
        n = 108 if ext == '.apl' else 130
        out = []
        for i in range(0, len(d) - n + 1, n):
            r = d[i:i+n]
            v = struct.unpack_from('<%dd' % ((n - 16) // 8), r, 16)
            out.append((_u16(r, 0), r[2:8].decode('cp1252').strip(), [round(x, 3) for x in v[:6]]))
        return out
    f = {'.dap': read_dap, '.dpl': read_dpl, '.pis': read_pis, '.sem': read_sem, '.typ': read_typ}.get(ext)
    return f(d) if f else {'bytes': len(d)}

if __name__ == '__main__':
    for p in sys.argv[1:]:
        print('==', os.path.basename(p)); r = read(p)
        print('\n'.join(map(str, r)) if isinstance(r, list) else r)
