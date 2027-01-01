"""ops.py: FAIR, one operation of the program's menus, saved. N is the names."""
from lib import *
def p(tag): print('--',tag,'|',' / '.join('\n'.join(text()).split('\n')[-3:]),flush=True)
def menu(): s.say(2,'Re-section hull')
def rescale(opt,f=None):
    menu(); s.say(8,'Enter option'); s.say(opt)
    if f is not None: time.sleep(.5); s.say(f,'Enter option')
    time.sleep(1); p('rescale')
def addline(k=1):
    menu(); time.sleep(.5); s.say(4,'position code')
    for i in range(k): time.sleep(.8); s.say(2); time.sleep(1.5)
    if 'position code' in '\n'.join(text())[-200:]: s.say(0,'Re-section hull')
def OPS(n):
    if n=='LENX2': rescale(3,2)
    elif n=='HGTX15': rescale(1,1.5)
    elif n=='WIDX15': rescale(2,1.5)
    elif n=='LINE2': menu(); s.say(5,'position code'); s.say(2); time.sleep(1); p('delline')
    elif n=='LINE4': addline(1)
    elif n=='LINE6': addline(3)
    elif n=='SECADD': menu(); s.say(1,'Enter required position'); s.say(1.5,'lin-no'); time.sleep(.5); s.key('q'); s.until('insert this section'); s.say('y','Re-section hull')
    elif n=='SECDEL': menu(); s.say(2,'removed'); s.say(3,'Do you mean'); s.say('y'); time.sleep(1); p('delsec')
    elif n=='STEMLIN2': menu(); s.say(7,'new line number'); s.say(2); time.sleep(1); p('stem')
for n in os.environ['N'].split():
    s.load('FAIR'); time.sleep(1); OPS(n); r=s.save(n)
    print(n,[l for l in r.split('\n') if 'written' in l],flush=True)
