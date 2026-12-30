#!/usr/bin/env python3
"""merge.py MAIN PICKUP OUT : join two takes. MAIN is used up to its return to the title, PICKUP from the title on."""
import json, subprocess, sys, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a, b, o = sys.argv[1:4]
r = lambda n: W + '/rec/%s' % n
open(r(o + '.txt'), 'w').write("file '%s.mkv'\nfile '%s.mkv'\n" % (a, b))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', r(o + '.txt'), '-c', 'copy', r(o + '.mkv')], check=True)
D = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', r(a + '.mkv')], capture_output=True, text=True).stdout)
ea, eb = json.load(open(r(a + '.json'))), json.load(open(r(b + '.json')))
cut = next(e['t'] for e in ea if e.get('name') == 'title2')
first = next(e['t'] for e in eb if e.get('name') == 'title2')
ev = [dict(e, name='loaded') if e.get('name') == 'title2' else e for e in ea if e['t'] <= cut]
ev += [dict(e, t=round(e['t'] + D, 3)) for e in eb if e['t'] >= first - .01]
json.dump(ev, open(r(o + '.json'), 'w'))
print('joined at', D)
