# re-record the last scene on the reopened map (run straight after take.py, program still open)
import json, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + '/take.py').read()
exec(src[:src.index('# ---- set up, off camera')].replace('__file__', repr(here + '/take.py')))
scenes = json.load(open(W + '/scenes.json'))
n = max(int(f[1:5]) for f in os.listdir(ST) if f.startswith('s'))
pos = (760, 480); move(496, 216)
scene('26'); zoom(130, 110, 620, 1.5); at(.05); move(500, 222, track=True); at(.35); move(425, 265, track=True, dur=1.2); at(.55); move(350, 305, track=True, dur=1.2); at(.7); move(238, 405, track=True, dur=1.5); at(.9); full(2.0); move(760, 480)
for s in scenes['22']:
    if s['k'] == 'zoom' and s['rect'][2] == 660: s['rect'] = [240, 215, 480]
json.dump(scenes, open(W + '/scenes.json', 'w'))
