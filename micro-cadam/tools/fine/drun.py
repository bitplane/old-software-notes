#!/usr/bin/env python3
"""drun.py FILE [-t] [NAME...]: make and file the drawings listed in FILE, one line each: NAME | action; action; ...
A line starting with + goes on from the line before. The machine is saved before each, and put back if a step fails."""
import sys,re,json,os,time
import mc
args=sys.argv[1:]; trace='-t' in args; nofile='-n' in args; args=[a for a in args if a not in('-t','-n')]
L=[]; MAC={}
for l in open(args[0]):
    l=l.rstrip('\n')
    if l.startswith('='): n,_,a=l[1:].partition('|'); MAC[n.strip()]=a.strip(); continue
    while '@' in l: l=re.sub(r'@(\w+)',lambda m:MAC[m[1]],l)
    if not l.strip() or l.startswith('#'): continue
    if l.startswith('+'): L[-1][1]+=';'+l[1:]
    else: n,_,a=l.partition('|'); L.append([n.strip(),a])
want=args[1:]
if want and want[0]=='from': i=[n for n,a in L].index(want[1]); L=L[i:]; want=[]
last=['']; lo=['']
plumb=True
def step(a):
    mc.do(a); s=mc.say(a)
    p=s.split(' | ',1); t=p[0].split('| ',1); x=s.split('|')[1:]
    if trace and not plumb:
        m=' '.join(y.strip() for y in x if y.strip()[:1]=='/'); o=' | '.join(y.strip() for y in x if 'View ' not in y and y.strip()[:1]!='/')
        mm=''.join(m.replace('?','').split()); d=sum(1 for w in mm.split('/') if w and w not in last[0]); o='(same)' if o==lo[0] else o; lo[0]=o if o!='(same)' else lo[0]; print('   %-16s %s%s'%(a,o,'  '+m if d>2 else ''),flush=True)
        if d>2: last[0]=mm
    return s
def fresh(n):
    step('win:1'); step('cen:0,0'); step('f1:FL'); step('w:START'); step('type:'+n+',1'); mc.expect('YN remove axis')
    step('yn'); mc.settle()
def file(n):
    step('park'); step('see:'+n); step('f1:FL'); step('w:FILE'); mc.expect('YN same name^YN create group')
    if 'create' in mc.say_line(): step('yn'); mc.expect('YN same name')
    step('key:ret'); mc.expect('Drawing filed^YN replace',30)
    if 'replace' in mc.say_line(): step('yn'); mc.expect('Drawing filed',30)
try:
    if nofile:
        if not mc.alive(): mc.boot()
        mc.do('load:base')
    for n,a in L:
        if want and n not in want: continue
        t=time.time(); nofile or mc.do('save:before')
        try:
            if trace: print('==',n)
            fresh(n)
            plumb=False
            for x in a.split(';'):
                if x.strip(): step(x.strip().replace('{semi}',chr(59)).replace('{sp}',' '))
            plumb=True
            if nofile: step('park'); step('see:'+n); print('drawn',n,'%.0fs'%(time.time()-t),flush=True); continue
            if a.strip().endswith('x:Drawing filed'): step('park'); step('see:'+n)
            else: file(n)
            print('ok  ',n,'%.0fs'%(time.time()-t),flush=True)
        except Exception as e:
            print('FAIL',n,repr(e)[:400],flush=True); mc.see('fail-'+n); plumb=True; mc.do('load:before' if not nofile else 'load:base')
finally: mc.pause()
