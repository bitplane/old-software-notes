#!/usr/bin/python3 -I
"""mksteps.py RUN.LOG - writes the table of plan/steps.md from plan.txt and the times of a rehearsal: Line | Step | Seconds | What"""
import sys, re
MENU = {(136,99,99):'Insert > Circle/Ellipse > Center and Point',(136,31,31):'Insert > Construction > Angular Line',(136,31,48):'Insert > Construction > Horizontal Line',(136,65,116):'Insert > Line > Irregular Polygon',(136,65,133):'Insert > Line > Rectangle',(136,65,65):'Insert > Line > Single',
 (136,167,167):'Insert > Dimension > Horizontal',(136,167,184):'Insert > Dimension > Vertical',(136,167,304):'Insert > Dimension > Angular',(136,150):'Insert > Text',(136,184):'Insert > Viewport',(268,48):'Modify > Stretch',(182,57):'Format > Create Hatch',(182,160):'Format > Send to Back',(97,31):'View > Redraw',(97,142):'View > Create View',(362,227):'Options > Units and Scale...',(62,142,193):'Edit > Clear > All Constructions'}
LINE = {}
for k, v in dict(new='off camera', units='a2', dimset='off camera', barkset='a1', trunk='b1', slants='b2', levels='b3', woodset='c1', board1='c1', board2='c2', board3='c2', sizes='c3', thicker='d1', newlevel='d2', stretch1='d2', stretch2='d3', unguide='e1', pickseat='e1', seats='e1', dashset='e2', leg='e2', cleat='e3', pickleg='e3', legs='e3', heartset='e4', heart='e4', ringset='e4', rings='e4', earthset='f1', earth='f1', grassset='f2', grass='f2', back='f2', angle='g1', view='g2', frame='g2', caption='g3', stripset='h1', strip='h1', names='h1', side='h2', stoneset='h2', stones='h2', height='h2', sets='h2', words='h3', title='h4', look='h4').items(): LINE[k] = v
steps = {}; order = []
for l in open('plan.txt'):
    l = l.rstrip('\n')
    if l.startswith('// '): n = l[3:]; steps[n] = []; order.append(n)
    elif l: steps[n].append(l)
sec = {}
for l in open(sys.argv[1]):
    m = re.match(r'\s*([\d.]+)\s+([\d.]+) s\s+(\S+)', l)
    if m: sec[m[3]] = float(m[2])
def say(l):
    c, _, r = l.partition(' ')
    if c in ('w', 'shot'): return ''
    if c == 'menu': v = list(map(int, r.split())); return MENU.get(tuple(v[:3])) or MENU.get(tuple(v[:2])) or 'menu ' + r
    return {'M':f'click {r}','S':f'Shift+click {r}','R':f'right-click {r}','L':f'point at {r}','D':f'drag {r.replace(" "," to ")}','P':f'type X, Y {r}','c':f'screen click {r}','r':f'screen right-click {r}','m':f'move to {r}','i':'press '+r.replace('|',' at '),'set':'set '+r.replace('|',' : '),'e':'field at x '+r.replace('|',': '),'f':f'`{r}`','t':f'type `{r}`','k':'key '+r}[c]
for n in order: print(f"| {LINE[n]} | {n} | {sec.get(n, 0):.1f} | {', '.join(x for x in map(say, steps[n]) if x)} |")
tot = {}
for n in order: tot[LINE[n]] = tot.get(LINE[n], 0) + sec.get(n, 0)
print({k: round(v, 1) for k, v in tot.items()}, round(sum(sec.values()), 1), file=sys.stderr)
