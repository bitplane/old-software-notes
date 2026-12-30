#!/usr/bin/env python3
"""Join take E (up to the rendering settings) and take F (the rendering) as take G, and write final.json."""
import json, subprocess as sp
from pathlib import Path
here = Path(__file__).resolve().parent
take = here.parent / 'take'
e = json.loads((take / 'E.json').read_text())
f = json.loads((take / 'F.json').read_text())
n = [b['name'] for b in e].index('size')
cut = round(e[n]['t0'] * 30) / 30
for b in f:
    for k in ('t0', 't1', 'acted'):
        b[k] += cut
    b['z'] = [[z[0] + cut] + z[1:] for z in b['z']]
(take / 'G.json').write_text(json.dumps(e[:n] + f))
sp.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(take / 'E.mkv'), '-i', str(take / 'F.mkv'),
        '-filter_complex', f'[0:v]trim=end_frame={round(cut * 30)},setpts=PTS-STARTPTS[a];[a][1:v]concat=n=2[v]',
        '-map', '[v]', '-c:v', 'libx264', '-threads', '4', '-preset', 'ultrafast', '-crf', '12', str(take / 'G.mkv')], check=True)
(here / 'final.json').write_text(json.dumps({'t': round(f[-1]['t1'] - 0.3, 3), 'rect': [90, 74, 1006]}))
