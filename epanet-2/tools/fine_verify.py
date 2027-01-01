#!/usr/bin/env python3
"""fine_verify.py [FOLDER] - read every .net of testdata/fine with epanet_net.py and compare it with the numbers typed (fine_gen.py)."""
import os, sys, runpy
here = os.path.dirname(os.path.abspath(__file__))
F = sys.argv[1] if len(sys.argv) > 1 else here + '/../../testdata/fine'
read = runpy.run_path(here + '/epanet_net.py')['read']
D = runpy.run_path(here + '/fine_gen.py')['D']
UNITS = {'Feet': 0, 'Meters': 1, 'Degrees': 2, 'None': 3}
bad, n = [], [0]
def eq(name, what, got, want):
    n[0] += 1
    if isinstance(got, str): got = got.strip()
    try: same = abs(float(got) - float(want)) <= 1e-9 * max(1, abs(float(want)))
    except (TypeError, ValueError): same = str(got).lower() == str(want).lower()
    if not same: bad.append('%s: %s is %r, typed %r' % (name, what, got, want))
for x in D:
    nm, sec = x['name'], x['sec']
    r = read('%s/%s.net' % (F, nm))
    nodes = {o['id']: o for k in ('junctions', 'reservoirs', 'tanks') for o in r[k]}
    links = {o['id']: o for k in ('pipes', 'pumps', 'valves') for o in r[k]}
    opt = r['options']
    def rows(s):
        for line in sec.get(s, []):
            if line.startswith(';'): continue
            body, _, note = line.partition(';')
            yield body.split(), note
    for f, note in rows('JUNCTIONS'):
        p = nodes[f[0]]['props']; eq(nm, f[0] + ' elevation', p[2], f[1])
        if 'DEMANDS' not in sec: eq(nm, f[0] + ' demand', p[3], f[2]); eq(nm, f[0] + ' pattern', p[4], f[3] if len(f) > 3 else '')
        if note: eq(nm, f[0] + ' description', p[0], note)
    got = {}
    for f, note in rows('DEMANDS'):
        d = nodes[f[0]]['demands'][got.setdefault(f[0], 0)].split('\r'); got[f[0]] += 1
        eq(nm, 'demand', d[0], f[1]); eq(nm, 'demand pattern', d[1].strip(), f[2] if len(f) > 2 else ''); eq(nm, 'category', d[2].strip(), note)
    for f, _ in rows('RESERVOIRS'):
        p = nodes[f[0]]['props']; eq(nm, 'head', p[2], f[1]); eq(nm, 'head pattern', p[3], f[2] if len(f) > 2 else '')
    for f, _ in rows('TANKS'):
        p = nodes[f[0]]['props']
        for i, v in enumerate(f[1:]): eq(nm, 'tank field %d' % i, p[2 + i], v)
    for f, note in rows('PIPES'):
        l = links[f[0]]; eq(nm, 'start', l['start'], f[1]); eq(nm, 'end', l['end'], f[2])
        for i, v in enumerate(f[3:]): eq(nm, f[0] + ' pipe field %d' % i, l['props'][2 + i], v)
        if note: eq(nm, 'pipe description', l['props'][0], note)
    for f, _ in rows('PUMPS'):
        l = links[f[0]]; eq(nm, 'start', l['start'], f[1]); eq(nm, 'end', l['end'], f[2])
        for k, v in zip(f[3::2], f[4::2]): eq(nm, 'pump ' + k, l['props'][{'HEAD': 2, 'POWER': 3, 'SPEED': 4, 'PATTERN': 5}[k]], v)
    for f, _ in rows('VALVES'):
        l = links[f[0]]
        eq(nm, 'valve diameter', l['props'][2], f[3]); eq(nm, 'valve type', l['props'][3], f[4]); eq(nm, 'setting', l['props'][4], f[5]); eq(nm, 'loss', l['props'][5], f[6])
    for f, _ in rows('TAGS'): eq(nm, 'tag', (nodes if f[0] == 'NODE' else links)[f[1]]['props'][1], f[2])
    for f, _ in rows('STATUS'): eq(nm, 'status', links[f[0]]['props'][6], f[1])
    for f, _ in rows('EMITTERS'): eq(nm, 'emitter', nodes[f[0]]['props'][6], f[1])
    for f, _ in rows('QUALITY'): eq(nm, 'init quality', nodes[f[0]]['props'][7], f[1])
    for f, _ in rows('SOURCES'):
        p = nodes[f[0]]['props']; eq(nm, 'source type', p[10], f[1]); eq(nm, 'source quality', p[8], f[2]); eq(nm, 'source pattern', p[9], f[3])
    for f, _ in rows('REACTIONS'):
        if f[0] in ('Bulk', 'Wall'): eq(nm, f[0], links[f[1]]['props'][{'Bulk': 7, 'Wall': 8}[f[0]]], f[2])
        elif f[0] == 'Tank': eq(nm, 'tank reaction', nodes[f[1]]['props'][11], f[2])
        elif f[0] == 'Order': eq(nm, 'order ' + f[1], opt[{'Bulk': 17, 'Wall': 18, 'Tank': 17}[f[1]]], {'0': 'Zero'}.get(f[2], f[2]) if f[1] == 'Wall' else f[2])
        else: eq(nm, ' '.join(f[:2]), opt[{'Global Bulk': 19, 'Global Wall': 20, 'Limiting Potential': 21, 'Roughness Correlation': 22}[' '.join(f[:2])]], f[2])
    for f, _ in rows('MIXING'):
        p = nodes[f[0]]['props']; eq(nm, 'mixing', p[9], f[1]); eq(nm, 'fraction', p[10], f[2])
    for f, _ in rows('ENERGY'):
        if f[0] == 'Pump': eq(nm, 'pump energy ' + f[2], links[f[1]]['props'][{'Efficiency': 7, 'Price': 8, 'Pattern': 9}[f[2]]], f[3])
        elif f[0] == 'Demand': eq(nm, 'demand charge', opt[35], f[2])
        else: eq(nm, ' '.join(f[:2]), opt[{'Global Efficiency': 32, 'Global Price': 33, 'Global Pattern': 34}[' '.join(f[:2])]], f[2])
    keys = {'Duration': 23, 'Hydraulic Timestep': 24, 'Quality Timestep': 25, 'Pattern Timestep': 26, 'Pattern Start': 27, 'Report Timestep': 28, 'Report Start': 29,
            'Start ClockTime': 30, 'Statistic': 31, 'Units': 0, 'Headloss': 1, 'Specific Gravity': 2, 'Viscosity': 3, 'Trials': 4, 'Accuracy': 5, 'Unbalanced': 6, 'Pattern': 7,
            'Demand Multiplier': 8, 'Emitter Exponent': 9, 'Diffusivity': 13, 'Tolerance': 15}
    for s in ('TIMES', 'OPTIONS'):
        for line in sec.get(s, []):
            if line.startswith('Quality ') and s == 'OPTIONS':
                f = line.split(); eq(nm, 'quality', opt[11], f[1])
                if f[1] == 'Trace': eq(nm, 'trace node', opt[14], f[2])
                continue
            k = next(k for k in sorted(keys, key=len, reverse=True) if line.startswith(k + ' ')); v = line[len(k) + 1:]
            if k == 'Statistic': v = {'AVERAGED': 'AVERAGE'}.get(v, v)
            eq(nm, k, opt[keys[k]], v)
    pats = {p['id']: p['values'] for p in r['patterns']}; seen = {}
    for f, _ in rows('PATTERNS'): seen.setdefault(f[0], []).extend(f[1:])
    for k, v in seen.items(): eq(nm, 'pattern ' + k, ' '.join('%g' % float(a) for a in pats.get(k, [])), ' '.join('%g' % float(a) for a in v))
    curves = {c['id']: c for c in r['curves']}; seen = {}
    for f, _ in rows('CURVES'): seen.setdefault(f[0], []).append((f[1], f[2]))
    for k, v in seen.items(): eq(nm, 'curve ' + k, str(list(zip(curves[k]['x'], curves[k]['y']))), str(v))
    for s, k in (('CONTROLS', 'controls'), ('RULES', 'rules')):
        if s in sec: eq(nm, s, '|'.join(a.strip() for a in r[k]), '|'.join(sec[s]))
    for f, _ in rows('COORDINATES'): eq(nm, 'X ' + f[0], nodes[f[0]]['x'], f[1]); eq(nm, 'Y ' + f[0], nodes[f[0]]['y'], f[2])
    seen = {}
    for f, _ in rows('VERTICES'): seen.setdefault(f[0], []).append((float(f[1]), float(f[2])))
    for k, v in seen.items(): eq(nm, 'vertices ' + k, str(links[k]['vertices']), str(v))
    for i, line in enumerate(sec.get('LABELS', [])):
        a, t, b = line.split('"'); lab = r['labels'][i]; ax, ay = a.split()
        eq(nm, 'label text', lab['text'], t); eq(nm, 'label X', lab['x'], ax); eq(nm, 'label Y', lab['y'], ay); eq(nm, 'anchor', lab['anchor'], b.strip())
    for line in sec['BACKDROP']:
        f = line.split()
        if f[0] == 'DIMENSIONS':
            for got, want in zip(r['dimensions'], f[1:]): eq(nm, 'dimension', got, want)
        elif f[0] == 'UNITS': eq(nm, 'map units', r['map_units'], UNITS[f[1]])
        elif f[0] == 'FILE': eq(nm, 'backdrop file', r['backdrop_file'], f[1])
    if 'TITLE' in sec: eq(nm, 'title', r['title'], sec['TITLE'][0]); eq(nm, 'notes', '|'.join(r['notes']), '|'.join(sec['TITLE'][1:]))
# the five made or changed by hand in the program
g = {k: read('%s/%s.net' % (F, k)) for k in ('label', 'label-font', 'label-meter', 'pipe', 'map-options', 'pipe-deleted', 'map-view')}
l = g['label-font']['labels'][0]
for k, w in (('font', 'Tahoma'), ('size', 18), ('bold', True), ('italic', True), ('x', 5000), ('y', 7000)): eq('label-font', k, l[k], w)
l = g['label-meter']['labels'][0]
for k, w in (('meter_type', 1), ('meter_id', 'J1'), ('x', 5000), ('y', 7000)): eq('label-meter', k, l[k], w)
for k, w in (('node_ids', True), ('link_ids', True), ('node_size', 6), ('background', 3)): eq('map-options', k, g['map-options']['map_options'][k], w)
eq('pipe-deleted', 'pipes', len(g['pipe-deleted']['pipes']), 0); eq('pipe-deleted', 'junctions', len(g['pipe-deleted']['junctions']), 2)
eq('map-view', 'bytes same as pipe.net', open(F + '/map-view.net', 'rb').read() == open(F + '/pipe.net', 'rb').read(), True)
for c in read(F + '/curves-reimported.net')['curves']:
    eq('curves-reimported', c['id'] + ' type', c['type'], 'PUMP'); eq('curves-reimported', c['id'] + ' prefixed', ': ' in c['comment'], True)
print(len(D) + 6, 'files,', n[0], 'values compared,', len(bad), 'differ')
for b in bad: print(' ', b)
