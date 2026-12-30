#!/usr/bin/env python3
"""retime.py WORK : record.json -> timed.json. The take is a list of screen states, so a line can be given a later start
in the middle of an action, or more room, without recording again: everything after it simply comes later."""
import json, sys
W = sys.argv[1]
rec = json.load(open(f'{W}/record.json'))
LEN = {a: float(b) for a, b in (l.split('\t') for l in open(f'{W}/voice/len.tsv').read().split('\n') if l)}
ORDER = [l.split('\t')[0] for l in open(f'{W}/tools/lines.tsv').read().split('\n') if l]
tl, ev = rec['timeline'], rec['events']
start = {d: t for t, k, d in ev if k == 'cue'}
clicks = [t for t, k, d in ev if k == 'click']
# extra lines begin with a click: (line they split, how many clicks into it)
for new, (old, n) in {'20b': ('20', 5), '21b': ('21', 2), '26b': ('26', 5), '27b': ('27', 6)}.items():
    start[new] = [t for t in clicks if t >= start[old]][n] - .6
shifts = []                       # (from time, seconds added)
end = [t for t, k, d in ev if k == 'end'][0]
added, voice_end = 0.0, 0.0
for i in ORDER:
    at = start[i]
    need = voice_end + .45 - (at + added)
    if need > 0:
        shifts.append((at, need)); added += need
    voice_end = at + added + LEN[i]
tail = max(0, voice_end + 3.0 - (end + added))
if tail: shifts.append((end, tail))
def mv(t): return t + sum(s for a, s in shifts if t >= a - 1e-6)
rec['timeline'] = [[mv(t), k] for t, k in tl]
rec['events'] = [[mv(t), k, d] for t, k, d in ev if k != 'cue'] + [[mv(start[i]), 'cue', i] for i in ORDER]
rec['events'].sort(key=lambda e: e[0])
# camera moves seen to cut words or the drawing in the first cut: better ones
BETTER = {(40, 40, 620): [-45, 20, 745], (44, 14, 400): [66, 14, 400], (14, 115, 420): [66, 115, 420],
          (44, 140, 360): [66, 140, 360], (60, 8, 330): [66, 8, 330]}
for t, k, d in rec['events']:
    if k == 'cam' and tuple(d[0]) in BETTER: d[0] = BETTER[tuple(d[0])]
json.dump(rec, open(f'{W}/timed.json', 'w'))
prev = 0.0
for i in ORDER:
    s = mv(start[i]); print(i, f'{s:.1f}', f'len {LEN[i]:.1f}', f'gap {s - prev:.1f}'); prev = s + LEN[i]
print('end', round(mv(end), 1))
