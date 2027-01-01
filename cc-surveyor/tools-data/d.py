import sys,time,os,re
from cc import *
import hand
s=CC(speed=12)
def sh(n,w=720,h=480): hand.grab(w,h).save(f'{D}/shots/{n}.png')
def txt():
    for l in lines()[:25]:
        if l.strip('~ '): print(re.sub('~{3,}','~~',l))

def ready():
    return 'Select Function' in '\n'.join(lines())
def keys_esc(n):
    for _ in range(n): s.key('Escape'); time.sleep(.25)
def atdos(): return any(l.startswith('C:') for l in lines())
def fresh(prog='cogo'):
    """quit to DOS and start a program again"""
    if not atdos():
        keys_esc(4); time.sleep(.5); b=lines()[0]
        if not atdos():
            s.menu('f','Quit'); time.sleep(1)
            if not atdos() and 'SURE' in '\n'.join(lines()): s.key('y'); time.sleep(1.5)
    if not atdos(): raise Problem('not at the DOS prompt')
    keys_esc(1); s.type(prog+'\n')
    for i in range(40):
        time.sleep(.5)
        if 'Settings' in lines()[0]: break
    time.sleep(1); keys_esc(3); time.sleep(.5)
    if not ready(): raise Problem(prog+' did not start')
def save(name):
    s.menu('f','Save'); s.say(name); s.quiet(.4)
    if 'Overwrite' in '\n'.join(lines()): s.key('y'); s.quiet(.4)
    s.esc(1)
    if name+'.CCC' not in '\n'.join(lines()[:3]): raise Problem('not saved: '+name)
def pts(*P):
    """(n,north,east[,elev[,desc]])"""
    s.points(*[tuple(list(p)+['']*(5-len(p))) for p in P])
