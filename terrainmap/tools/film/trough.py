#!/usr/bin/env python3
"""Line 17 is long: run the pointer back to the trough and up again, using the stills already taken on that path."""
import json, sys
W = sys.argv[1]; S = json.load(open(W + '/scenes.json'))
s = S['17']; m = [e for e in s if e['k'] == 'move']
if len(m) == 2:
    up, nudge = m; start = s[0]['still']
    back = dict(k='move', a=up['b'], b=up['a'], dur=up['dur'],
                frames=sorted([[round(1 - f, 4), n] for f, n in up['frames'][:-1]] + [[1.0, start]]))
    S['17'] = s[:s.index(up) + 1] + [dict(k='at', f=.33), back, dict(k='at', f=.72), up, nudge]
    json.dump(S, open(W + '/scenes.json', 'w'))
