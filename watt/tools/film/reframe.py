"""reframe the camera after looking at the first cut (edits the take's logs; run once)"""
import json, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/take/t'
def Z(x, y, w, dur=0.9): return {'t': 'zoom', 'x': x, 'y': y, 'w': w, 'dur': dur}
swap = {(345,192,530): {'L01': (230,122,680), 'L04': (340,185,560)}, (300,165,640): (200,118,720), (330,130,580): (300,130,620),
        (360,140,500): (300,200,540), (0,85,420): (0,80,600), (150,300,660): (124,70,900), (350,300,660): (124,70,900),
        (345,170,560): (220,122,680), (330,160,600): (220,122,680), (355,195,520): (230,125,665), (0,75,640): (0,80,780)}
for p in ('part1', 'part2'):
    path = '%s/%s.json' % (W, p)
    out, cur = [], None
    for e in json.load(open(path)):
        if e['t'] == 'zoom':
            new = swap.get((e['x'], e['y'], e['w']))
            if isinstance(new, dict): new = new.get(cur)
            if new: e['x'], e['y'], e['w'] = new
        out.append(e)
        if e['t'] == 'line':
            cur = e['id']
            add = {'L07': Z(220,122,680), 'L08': Z(0,0,1024,0), 'L10': Z(300,80,600,2)}.get(cur)
            if add: out.append(add)
        if cur == 'L09' and e['t'] == 'click' and sum(1 for x in out if x['t'] == 'click') and out[-1] is e:
            seen = [x for x in out[[i for i, x in enumerate(out) if x.get('id') == 'L09'][0]:] if x['t'] == 'click']
            if len(seen) == 2: out.append(Z(100,60,860,3))
    json.dump(out, open(path, 'w'))
