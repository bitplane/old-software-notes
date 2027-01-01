#!/usr/bin/env python3
"""pvread.py FILE.PVI... - prints a PV Elite (demo 1.0, 1995) vessel file as JSON. Python 3, no packages.
The layout is in format.md. read(path) returns the same as a dict."""
import json, struct, sys
REC = 384                                   # 24 texts of 16 bytes
PARTS = {1: 'cylinder', 2: 'elliptical head', 3: 'torispherical head', 4: 'half sphere', 5: 'cone', 6: 'flat head', 7: 'flange', 8: 'skirt'}
ORIENT = {1: 'up', 2: 'down', 3: 'left', 4: 'right'}
WIND = {1: 'ASCE', 2: 'UBC', 3: 'NBC', 4: 'USER DEFINE'}
SEISMIC = {1: 'ASCE-88', 2: 'UBC', 3: 'NBC', 4: 'ASCE-93'}          # 1 and 3 weren't saved: their place in the list
PART1 = 'from to type orient length diameter wall corrosion p_int t_int p_ext t_ext wind_mult material eff_long eff_circ s1 s2 s3 density matthk m22 m23 chart'.split()
PART2 = {2: {1: 'head_factor'}, 3: {2: 'crown', 3: 'knuckle'},
         5: {4: 'diameter_to', 5: 'cone_length_in', 6: 'half_angle', 7: 'knuckle_large_r', 8: 'knuckle_large_t', 9: 'knuckle_small_r', 10: 'knuckle_small_t', 13: 'toriconical'},
         6: {11: 'small_diameter', 12: 'attach_factor'}, 7: {1: 'outside_diameter', 2: 'flange_thickness', 3: 'hub_small', 4: 'hub_large'},
         8: {1: 'base_inner', 2: 'base_outer', 3: 'base_thickness', 4: 'top_ring', 5: 'diameter_at_base', 6: 'gussets', 7: 'top_inner', 8: 'top_outer',
             9: 'top_thickness', 10: 'top_height', 11: 'gusset_count', 12: 'gusset_pairs', 13: 'gusset_thickness', 14: 'gusset_height'}}
DETAIL = {1: ('saddle', 'width height angle plate wear_width wear_thickness wear_angle'), 2: ('platform', 'start end area weight'),
          3: ('packing', 'height density'), 4: ('liquid', 'height density'), 5: ('insulation', 'height thickness density'), 6: ('lining', 'height thickness density'),
          7: ('ring', 'inner thickness outer material'), 8: ('nozzle', 'size schedule class angle blind weight grade'), 9: ('tray', 'spacing count weight liquid_height liquid_density'),
          10: ('legs', 'circle orient count section length'), 11: ('lugs', 'count circle height width weight'), 12: ('weight', 'weight'), 13: ('force', 'fx fy fz mx my mz')}


def text(b):
    return b.split(b'\0')[0].decode('latin-1').strip()


def value(s):
    try:
        f = float(s)
    except ValueError:
        return s
    return int(f) if f == int(f) and abs(f) < 1e15 else f


def read(path):
    d = open(path, 'rb').read()
    if d[4:10] != b'vesbld':
        raise ValueError(path + ': not a PVI file')
    nparts, ndetails = struct.unpack_from('<II', d, 14)
    nblocks = struct.unpack_from('<I', d, 30)[0]
    pairs = (nblocks + 4) // 5
    S, P = 4 + 2 * pairs, 10 + 2 * pairs
    rec = lambda i: d[i * REC:(i + 1) * REC]
    T = lambda i: [value(text(rec(i)[j * 16:j * 16 + 16])) for j in range(24)]
    # heading text: 64-byte blocks, five in the first 320 bytes of each pair of records
    blocks = [rec(4 + 2 * (n // 5))[(n % 5) * 64:(n % 5) * 64 + 64] for n in range(nblocks)]
    out = {'bytes': len(d), 'records': len(d) // REC, 'nparts': nparts, 'ndetails': ndetails, 'text_blocks': nblocks,
           'version_float': round(struct.unpack_from('<f', d, 10)[0], 4),
           'units': text(d[2 * REC + 88:2 * REC + 104]),
           'heading': [b.split(b'\0')[0].decode('latin-1').strip() for b in blocks[:3]],
           'title': b''.join(b.split(b'\0')[0] for b in blocks[3:]).decode('latin-1'), 'parts': [], 'details': []}
    a, b, w, se = T(S), T(S + 1), T(S + 2), T(S + 4)
    st = dict(zip('design_p design_t hydro_type hydro_position proj_top proj_bottom min_metal_t construction service radiography misc_weight higher_long '
                  'box_internal box_external box_rings box_axial flange_to_top'.split(), a[:17]))
    st['load_cases'] = a[20:24] + b[:8]
    st['wind_code'] = WIND.get(w[0], w[0])
    st.update(wind_speed=w[1], exposure=w[2], wind_importance=w[3], roughness=w[4], base_elevation=w[5], wind_text7=w[6], hydro_wind_pct=w[7], wind_profile=[])
    st['wind_profile'] = [[w[i], w[i + 1]] for i in range(20, 24, 2) if w[i] not in ('', 0)]
    if st['wind_code'] == 'USER DEFINE':       # nine pairs of height and pressure: texts 21 to 24 here, then the next record
        flat = w[20:24] + T(S + 3)[:14]
        st['wind_profile'] = [[flat[i], flat[i + 1]] for i in range(0, 18, 2) if flat[i] not in ('', 0)]
    st['seismic_code'] = SEISMIC.get(se[0], se[0])
    st['seismic'] = se[:8]
    out['settings'] = st
    for n in range(nparts):
        first, second = T(P + 2 * n), T(P + 2 * n + 1)
        p = dict(zip(PART1, first))
        p['kind'] = PARTS.get(p['type'], p['type'])
        p['orient_name'] = ORIENT.get(p['orient'], p['orient'])
        for i, name in PART2.get(p['type'], {}).items():
            p[name] = second[i - 1]
        out['parts'].append(p)
    for n in range(ndetails):                  # all the details follow all the parts, one record each
        t = T(P + 2 * nparts + n)
        kind, names = DETAIL.get(t[1], ('type %s' % t[1], ''))
        x = {'node': t[0], 'kind': kind, 'name': str(text(rec(P + 2 * nparts + n)[32:48])), 'dist': t[3]}
        x.update(zip(names.split(), t[4:]))
        out['details'].append(x)
    return out


if __name__ == '__main__':
    for f in sys.argv[1:]:
        print(json.dumps({'file': f.split('/')[-1], **read(f)}, ensure_ascii=False))
