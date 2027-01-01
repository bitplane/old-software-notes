"""gen.py - the list of drawings: writes one EPANET input file per drawing into prefix/drive_c/d/src and list.json.
EPANET opens each one, then saves its own .net and exports."""
import os, json, struct
W = os.path.expanduser(os.environ.get('WORK', '~/work/epanet-2'))
D = []
ORDER = 'TITLE JUNCTIONS RESERVOIRS TANKS PIPES PUMPS VALVES TAGS DEMANDS STATUS PATTERNS CURVES CONTROLS RULES ENERGY EMITTERS QUALITY SOURCES REACTIONS MIXING TIMES REPORT OPTIONS COORDINATES VERTICES LABELS BACKDROP'.split()
BD = ['DIMENSIONS 0 0 10000 10000', 'UNITS None']
def add(name, what, pair, sec, show=None, ex=()):
    s = dict(sec); s.setdefault('BACKDROP', BD)
    D.append(dict(name=name, what=what, pair=pair, sec=s, show=show, ex=list(ex)))
def m(base, **kw):
    s = {k: list(v) for k, v in base.items()}
    for k, v in kw.items(): s[k] = v
    return s
def app(base, **kw):
    s = {k: list(v) for k, v in base.items()}
    for k, v in kw.items(): s[k] = s.get(k, []) + v
    return s
C = ('node', 5000, 5000); P = ('node', 5000, 5000)     # double-click here: node or pipe middle
J = {'JUNCTIONS': ['J1 100 0'], 'COORDINATES': ['J1 5000 5000']}
TK = {'TANKS': ['T1 100 10 0 20 50 0'], 'COORDINATES': ['T1 5000 5000']}
RS = {'RESERVOIRS': ['R1 150'], 'COORDINATES': ['R1 5000 5000']}
PP = {'JUNCTIONS': ['J1 100 0', 'J2 100 0'], 'PIPES': ['P1 J1 J2 1000 12 100 0 Open'],
      'COORDINATES': ['J1 2000 5000', 'J2 8000 5000']}
PU = {'RESERVOIRS': ['R1 100'], 'JUNCTIONS': ['J1 100 0'], 'PUMPS': ['PU1 R1 J1 HEAD C1'], 'CURVES': ['C1 600 150'],
      'COORDINATES': ['R1 2000 5000', 'J1 8000 5000']}
V = {'JUNCTIONS': ['J1 100 0', 'J2 100 0'], 'VALVES': ['V1 J1 J2 12 PRV 50 0'], 'COORDINATES': ['J1 2000 5000', 'J2 8000 5000']}
PAT = ['PAT1 0.5 1.0 1.5']

add('empty', 'new project, nothing in it', '', {})
add('junction', 'junction J1 at (5000,5000), elevation 100, demand 0', 'empty', J, C, ['dxf'])
add('junction-elevation-123.45', 'elevation 123.45', 'junction', m(J, JUNCTIONS=['J1 123.45 0']), C)
add('junction-demand-250', 'base demand 250.5', 'junction', m(J, JUNCTIONS=['J1 100 250.5']), C)
add('junction-demand-pattern', 'demand 250.5 with pattern PAT1 (0.5 1.0 1.5)', 'junction-demand-250', m(J, JUNCTIONS=['J1 100 250.5 PAT1'], PATTERNS=PAT), C)
add('junction-two-demands', 'two demands: 10 "houses" with PAT1 and 20.5 "fire" without a pattern', 'junction', m(J, DEMANDS=['J1 10 PAT1 ;houses', 'J1 20.5 ;fire'], PATTERNS=PAT), C)
add('junction-description-tag', 'description "Market square", tag "zone-A"', 'junction', m(J, JUNCTIONS=['J1 100 0 ;Market square'], TAGS=['NODE J1 zone-A']), C)
add('junction-accents', 'description "Éàüçñß øå 25°C µ ½", Windows-1252 bytes', 'junction-description-tag', m(J, JUNCTIONS=['J1 100 0 ;Éàüçñß øå 25°C µ ½']), C)
add('junction-emitter', 'emitter coefficient 0.75', 'junction', m(J, EMITTERS=['J1 0.75']), C)
add('junction-quality-source', 'initial quality 1.25, source quality 2.5 type SETPOINT with pattern PAT1; quality parameter Chemical', 'junction',
    m(J, QUALITY=['J1 1.25'], SOURCES=['J1 SETPOINT 2.5 PAT1'], PATTERNS=PAT, OPTIONS=['Quality Chlorine mg/L']), C)
add('junction-long-id', 'ID ABCDEFGHIJKLMNOPQRSTUVWXYZ01234 (31 characters)', 'junction', {'JUNCTIONS': ['ABCDEFGHIJKLMNOPQRSTUVWXYZ01234 100 0'], 'COORDINATES': ['ABCDEFGHIJKLMNOPQRSTUVWXYZ01234 5000 5000']}, C)
def far(name, what, x, y, x0, y0, x1, y1):
    add(name, what, 'junction', {'JUNCTIONS': ['J1 100 0'], 'COORDINATES': ['J1 %s %s' % (x, y)], 'BACKDROP': ['DIMENSIONS %s %s %s %s' % (x0, y0, x1, y1), 'UNITS None']}, None, ['dxf'])
far('coords-negative', 'junction at (-5000,-2500), map -10000..0', -5000, -2500, -10000, -7500, 0, 2500)
far('coords-large', 'junction at (123456789.25,987654321.5)', 123456789.25, 987654321.5, 123451789.25, 987649321.5, 123461789.25, 987659321.5)
far('coords-small', 'junction at (0.001234,0.005678), map 0..0.01', 0.001234, 0.005678, 0, 0, 0.01, 0.01)
add('coords-none', 'two junctions, only J1 has coordinates', 'junction', {'JUNCTIONS': ['J1 100 0', 'J2 100 0'], 'PIPES': ['P1 J1 J2 1000 12 100 0 Open'], 'COORDINATES': ['J1 5000 5000']})
add('elevation-negative', 'elevation -12.5, demand -40 (an inflow)', 'junction', m(J, JUNCTIONS=['J1 -12.5 -40']), C)

add('reservoir', 'reservoir R1 at (5000,5000), head 150', 'empty', RS, C, ['dxf'])
add('reservoir-head-pattern', 'head pattern PAT1', 'reservoir', m(RS, RESERVOIRS=['R1 150 PAT1'], PATTERNS=PAT), C)
add('tank', 'tank T1 at (5000,5000): elevation 100, levels 10/0/20, diameter 50, min volume 0', 'empty', TK, C, ['dxf'])
add('tank-sizes', 'elevation 111, levels 5.5/1.25/15.75, diameter 40.5, min volume 500', 'tank', m(TK, TANKS=['T1 111 5.5 1.25 15.75 40.5 500']), C)
add('tank-volume-curve', 'volume curve VC: (0,0) (10,8000) (20,20000)', 'tank', m(TK, TANKS=['T1 100 10 0 20 50 0 VC'], CURVES=[';odd shaped tank', 'VC 0 0', 'VC 10 8000', 'VC 20 20000']), C)
add('tank-mixing', 'mixing model 2COMP, fraction 0.25, reaction coefficient -0.4', 'tank', m(TK, MIXING=['T1 2COMP 0.25'], REACTIONS=['Tank T1 -0.4']), C)

add('pipe', 'junctions J1 (2000,5000), J2 (8000,5000), elevation 100; pipe P1: length 1000, diameter 12, roughness 100, loss 0, open', 'junction', PP, P, ['dxf', 'emf'])
for n, w, line in [('pipe-length-2500', 'length 2500.5', 'P1 J1 J2 2500.5 12 100 0 Open'), ('pipe-diameter-6', 'diameter 6', 'P1 J1 J2 1000 6 100 0 Open'),
        ('pipe-roughness-130', 'roughness 130', 'P1 J1 J2 1000 12 130 0 Open'), ('pipe-loss-2.5', 'loss coefficient 2.5', 'P1 J1 J2 1000 12 100 2.5 Open'),
        ('pipe-closed', 'status Closed', 'P1 J1 J2 1000 12 100 0 Closed'), ('pipe-checkvalve', 'status CV (check valve)', 'P1 J1 J2 1000 12 100 0 CV'),
        ('pipe-reversed', 'drawn from J2 to J1', 'P1 J2 J1 1000 12 100 0 Open')]:
    add(n, w, 'pipe', m(PP, PIPES=[line]), P)
add('pipe-reactions', 'bulk coefficient -0.5, wall coefficient -1.5', 'pipe', m(PP, REACTIONS=['Bulk P1 -0.5', 'Wall P1 -1.5']), P)
add('pipe-description-tag', 'description "High Street main", tag "cast-iron"', 'pipe', m(PP, PIPES=['P1 J1 J2 1000 12 100 0 Open ;High Street main'], TAGS=['LINK P1 cast-iron']), P)
add('pipe-3-vertices', 'vertices (3500,7000) (5000,3000) (6500,7000) in that order', 'pipe', m(PP, VERTICES=['P1 3500 7000', 'P1 5000 3000', 'P1 6500 7000']), None, ['dxf', 'emf'])
add('pipes-two-parallel', 'second pipe P2 between the same nodes, through vertex (5000,6500)', 'pipe', m(PP, PIPES=['P1 J1 J2 1000 12 100 0 Open', 'P2 J1 J2 1000 8 100 0 Open'], VERTICES=['P2 5000 6500']), None, ['dxf'])

add('pump', 'reservoir R1 (2000,5000) head 100, junction J1 (8000,5000), pump PU1 with curve C1 = one point (600,150)', 'pipe', PU, P, ['dxf'])
add('pump-curve-3-points', 'curve C1: (0,200) (600,150) (1200,40)', 'pump', m(PU, CURVES=['C1 0 200', 'C1 600 150', 'C1 1200 40']), P)
add('pump-power-10', 'constant power 10 hp instead of a curve', 'pump', {k: v for k, v in m(PU, PUMPS=['PU1 R1 J1 POWER 10']).items() if k != 'CURVES'}, P)
add('pump-speed-pattern', 'speed 0.8, speed pattern PAT1', 'pump', m(PU, PUMPS=['PU1 R1 J1 HEAD C1 SPEED 0.8 PATTERN PAT1'], PATTERNS=PAT), P)
add('pump-closed', 'initial status Closed', 'pump', m(PU, STATUS=['PU1 Closed']), P)
add('pump-energy', 'efficiency curve EC (300,60)(600,75)(900,65), energy price 0.12, price pattern PAT1', 'pump',
    app(PU, CURVES=[';pump efficiency', 'EC 300 60', 'EC 600 75', 'EC 900 65'], PATTERNS=PAT, ENERGY=['Pump PU1 Efficiency EC', 'Pump PU1 Price 0.12', 'Pump PU1 Pattern PAT1']), P)

add('valve-prv', 'junctions (2000,5000) (8000,5000); valve V1 diameter 12, PRV setting 50, loss 0', 'pipe', V, P, ['dxf'])
for ty, setting in [('PSV', 50), ('PBV', 5), ('FCV', 300), ('TCV', 20)]:
    add('valve-' + ty.lower(), 'type %s, setting %s' % (ty, setting), 'valve-prv', m(V, VALVES=['V1 J1 J2 12 %s %s 0' % (ty, setting)]), P)
add('valve-gpv', 'type GPV with headloss curve HL (0,0) (500,5) (1000,18)', 'valve-prv', m(V, VALVES=['V1 J1 J2 12 GPV HL 0'], CURVES=[';loss through the valve', 'HL 0 0', 'HL 500 5', 'HL 1000 18']), P)
add('valve-fixed-open', 'fixed status Open', 'valve-prv', m(V, STATUS=['V1 Open']), P)

L = dict(PP, LABELS=['5000 7000 "Label one"'])
add('label', 'pipe drawing plus label "Label one" at (5000,7000)', 'pipe', L, None, ['dxf', 'emf'])
add('label-anchored', 'label anchored to node J1', 'label', m(L, LABELS=['5000 7000 "Label one" J1']), ('node', 5000, 7000, 'text'))
add('label-accents', 'label text "Éàüçñß 25°C µ ½ €"', 'label', m(L, LABELS=['5000 7000 "Éàüçñß 25°C µ ½ €"']), None, ['dxf'])
add('label-long', 'label of 200 characters ("abcdefghij" 20 times)', 'label', m(L, LABELS=['500 7000 "%s"' % ('abcdefghij' * 20)]), None, ['dxf'])

add('patterns', 'PAT1: 3 factors 0.5 1.0 1.5 with description "Morning peak"; DAY: 24 factors 0.1, 0.2 ... 2.4', 'junction',
    m(J, PATTERNS=[';Morning peak', 'PAT1 0.5 1.0 1.5', ';Hourly'] + ['DAY ' + ' '.join('%.1f' % (i / 10) for i in range(a, a + 6)) for a in (1, 7, 13, 19)]), ('cat', 7))
add('curves-four-types', 'curves PC (pump), EC (efficiency), VC (volume), HC (headloss), each with a description', 'junction',
    m(J, CURVES=[';pump one', 'PC 600 150', ';efficiency one', 'EC 300 60', 'EC 600 75', ';volume one', 'VC 0 0', 'VC 20 5000', ';headloss one', 'HC 0 0', 'HC 100 2.5']), ('cat', 8))
CT = m(PP, TANKS=['T1 100 10 0 20 50 0'], PIPES=PP['PIPES'] + ['P2 J2 T1 500 12 100 0 Open'], COORDINATES=PP['COORDINATES'] + ['T1 8000 8000'])
add('controls-none', 'pipe drawing plus tank T1 (8000,8000) and pipe P2 J2-T1, no controls', 'pipe', CT)
add('controls-simple', 'three simple controls on P1: CLOSED AT TIME 5, OPEN AT CLOCKTIME 6:30 AM, CLOSED IF NODE T1 ABOVE 19.5', 'controls-none',
    m(CT, CONTROLS=['LINK P1 CLOSED AT TIME 5', 'LINK P1 OPEN AT CLOCKTIME 6:30 AM', 'LINK P1 CLOSED IF NODE T1 ABOVE 19.5']), ('cat', 9))
add('controls-rule', 'one rule-based control "full" closing P1 when T1 level is above 19', 'controls-none',
    m(CT, RULES=['RULE full', 'IF TANK T1 LEVEL ABOVE 19', 'THEN LINK P1 STATUS IS CLOSED', 'ELSE LINK P1 STATUS IS OPEN', 'PRIORITY 2']), ('cat', 9))

def opt(name, what, pair, **kw): add(name, what, pair, m(PP, **kw), None)
opt('units-lps', 'flow units LPS (metric)', 'pipe', OPTIONS=['Units LPS'])
opt('headloss-dw', 'headloss formula D-W', 'pipe', OPTIONS=['Headloss D-W'])
opt('headloss-cm', 'headloss formula C-M', 'pipe', OPTIONS=['Headloss C-M'])
opt('options-hydraulic', 'specific gravity 1.2, viscosity 1.3, trials 55, accuracy 0.0005, unbalanced STOP, default pattern PAT1, demand multiplier 2.5, emitter exponent 0.6', 'pipe',
    OPTIONS=['Specific Gravity 1.2', 'Viscosity 1.3', 'Trials 55', 'Accuracy 0.0005', 'Unbalanced STOP', 'Pattern PAT1', 'Demand Multiplier 2.5', 'Emitter Exponent 0.6'], PATTERNS=PAT)
opt('options-quality-age', 'quality parameter Age', 'pipe', OPTIONS=['Quality Age'])
opt('options-quality-trace', 'quality: trace from node J1, diffusivity 1.5, tolerance 0.02', 'pipe', OPTIONS=['Quality Trace J1', 'Diffusivity 1.5', 'Tolerance 0.02'])
opt('options-reactions', 'bulk order 2, tank order 2, wall order 0, global bulk -0.3, global wall -0.7, limiting potential 1.5, roughness correlation 0.5', 'pipe',
    REACTIONS=['Order Bulk 2', 'Order Tank 2', 'Order Wall 0', 'Global Bulk -0.3', 'Global Wall -0.7', 'Limiting Potential 1.5', 'Roughness Correlation 0.5'])
opt('options-times', 'duration 72:00, hydraulic step 0:30, quality step 0:02, pattern step 2:00, pattern start 1:00, report step 3:00, report start 6:00, start clocktime 7 AM, statistic AVERAGED', 'pipe',
    TIMES=['Duration 72:00', 'Hydraulic Timestep 0:30', 'Quality Timestep 0:02', 'Pattern Timestep 2:00', 'Pattern Start 1:00', 'Report Timestep 3:00', 'Report Start 6:00', 'Start ClockTime 7 AM', 'Statistic AVERAGED'])
opt('options-energy', 'global efficiency 65, global price 0.15, price pattern PAT1, demand charge 4.5', 'pipe', ENERGY=['Global Efficiency 65', 'Global Price 0.15', 'Global Pattern PAT1', 'Demand Charge 4.5'], PATTERNS=PAT)
opt('title-notes', 'title "Test network for title and notes", two lines of notes', 'pipe', TITLE=['Test network for title and notes', 'First line of notes.', 'Second line, with accents: é à ü.'])
for u in ('Feet', 'Meters', 'Degrees'):
    ex = ['dxf'] if u == 'Feet' else []
    add('map-units-' + u.lower(), 'map units %s, dimensions -100,-50 to 100,50; junctions at (-60,0) and (60,0)' % u, 'pipe',
        m(PP, COORDINATES=['J1 -60 0', 'J2 60 0'], BACKDROP=['DIMENSIONS -100 -50 100 50', 'UNITS ' + u]), None, ex)
add('backdrop', 'our own 200x100 bitmap C:\\d\\src\\backdrop.bmp as backdrop', 'pipe', m(PP, BACKDROP=BD + ['FILE C:\\d\\src\\backdrop.bmp', 'OFFSET 0 0']), None, ['emf'])

# a grid
N = 15; g = {'JUNCTIONS': [], 'PIPES': [], 'COORDINATES': [], 'RESERVOIRS': ['R1 300'], 'LABELS': ['500 9800 "Grid of 15 by 15 junctions"']}
for r in range(N):
    for c in range(N):
        n = 'N%d-%d' % (r, c); g['JUNCTIONS'].append('%s %d %d' % (n, 100 + r + c, 1 + (r * c) % 7))
        g['COORDINATES'].append('%s %d %d' % (n, 1000 + 570 * c, 1000 + 570 * r))
        if c: g['PIPES'].append('H%d-%d N%d-%d %s %d %d 100' % (r, c, r, c - 1, n, 500 + 10 * c, 6 + 2 * (r % 4)))
        if r: g['PIPES'].append('V%d-%d N%d-%d %s %d %d 100' % (r, c, r - 1, c, n, 500 + 10 * r, 6 + 2 * (c % 4)))
g['PIPES'].append('FEED R1 N0-0 100 24 130'); g['COORDINATES'].append('R1 300 300')
add('grid-225-junctions', '225 junctions N0-0..N14-14 at (1000+570c, 1000+570r), elevation 100+r+c, demand 1+(r*c)%7; 420 grid pipes, reservoir R1 and pipe FEED', '', g, None, ['dxf', 'emf'])

def bmp(path, w=200, h=100):
    rows = b''
    for y in range(h):
        row = b''.join(bytes((200, 220, 200)) if (x // 20 + y // 20) % 2 else bytes((235, 235, 250)) for x in range(w))
        rows += row + b'\0' * (-len(row) % 4)
    open(path, 'wb').write(b'BM' + struct.pack('<IHHI', 54 + len(rows), 0, 0, 54) + struct.pack('<IiiHHIIiiII', 40, w, h, 1, 24, 0, len(rows), 2835, 2835, 0, 0) + rows)

if __name__ == '__main__':
    d = W + '/prefix/drive_c/d/src'; os.makedirs(d, exist_ok=True); os.makedirs(W + '/prefix/drive_c/d/out', exist_ok=True)
    bmp(d + '/backdrop.bmp')
    for x in D:
        text = ''.join('[%s]\r\n%s' % (k, ''.join(('%s\r\n' if k == 'TITLE' else ' %s\r\n') % l for l in x['sec'][k])) for k in ORDER if k in x['sec']) + '[END]\r\n'
        open('%s/%s.inp' % (d, x['name']), 'wb').write(text.encode('cp1252'))
    json.dump([{k: v for k, v in x.items() if k != 'sec'} for x in D], open(W + '/list.json', 'w'))
    print(len(D))
