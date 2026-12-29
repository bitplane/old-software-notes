"""steps.py : script.txt + voice lengths -> steps for auto.lua ; steps.py GAP"""
import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); V = json.load(open(H+'/voice.json')); out = ['w 1', 'rec film']; cur = None
def end():
    if cur: out.append(f"hold {V[cur]['sec']+0.65:.2f}"); out.append(f's F_{cur}')
for l in open(H+'/script.txt').read().split('\n'):
    if not l or l[0] == '#': continue
    if l[0] == '=': end(); cur = l.split()[1]; out.append('cue '+cur)
    elif l.startswith('cam'): out.append('mark '+l)
    else: out.append(l)
end(); out += ['w 3', 'endrec']; open(H+'/film.st', 'w').write('\n'.join(out)+'\n')
