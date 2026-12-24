"""v3.py - Hullform 3.28 on top of hf.py: V3().hull('BOX',[(0,[(.5,.3,0,0),(.5,-.2,0,1),(0,-.2,0,1)]),...]) types a whole hull in by numbers and saves it.
Each section is (position, a row for each line: distance from the middle, height, side control, vertical control), heights as shown on the screen."""
from hf import *
MAIN='Enter required option (0-5)'
def num(v): t='%.4f'%v; return t.rstrip('0').rstrip('.') or '0'
class V3(Hand):
    def until(s,*what,limit=12):
        t0=time.time()
        while time.time()-t0<limit:
            t='\n'.join(text())
            for w in what:
                if w in t: time.sleep(.08); return t
            time.sleep(.05)
        raise Problem(f'never saw {what}: {t}')
    def say(s,line,*what):
        """types a line and Return, then waits for one of the texts"""
        s.type(str(line)); s.key('Return'); time.sleep(.25); return s.until(*what) if what else None
    def main(s):
        """goes back to the main menu"""
        for i in range(14):
            t='\n'.join(text())
            if 'Exit requested' in t: s.say('n'); time.sleep(.3); continue
            if MAIN in t and 'MAIN MENU' in t:
                time.sleep(.3)
                if '\n'.join(text())==t: return
                continue
            s.key('Return'); time.sleep(.5)
        raise Problem('no main menu: '+t)
    def section(s,n,rows,pos=None,shut=True):
        """types the numbers of section n; the screen must show the Change hull lines menu"""
        s.say(3,'Edit section parameters directly'); s.say(1,'Enter section number'); s.say(n,f'Current section: '); s.say(4,'Enter index')
        if pos is not None: s.say('0.0 '+num(pos),'Enter index')
        for i,r in enumerate(rows,1):
            for j,v in enumerate(r,1): s.type(f'{i}.{j} {num(v)}\n'); time.sleep(.18)
        time.sleep(.3)
        t='\n'.join(text()); s.say('','Edit section parameters directly'); s.say('','Re-section hull'); return t
    def add(s,pos):
        s.say(1,'Enter required position'); s.say(num(pos),'lin-no'); time.sleep(.3); s.key('q'); s.until('insert this section'); s.say('y','Re-section hull')
    def clear(s):
        s.main(); s.say(2,'Delete current hull'); s.say(10,'Are you sure','Re-section'); 
        if 'Are you sure' in '\n'.join(text()): s.say('y')
        s.main()
    def save(s,name):
        s.main(); s.say(1,'Write hull lines to file'); s.say(2,'Enter file name'); s.say(name); time.sleep(.5); t='\n'.join(text())
        if '(Y/N)' in t: s.say('y'); time.sleep(.5); t='\n'.join(text())
        s.main(); return t
    def load(s,name):
        s.main(); s.say(1,'Write hull lines to file'); s.say(1,'Enter file name'); s.say(name); time.sleep(.5); t='\n'.join(text()); s.main(); return t
    def hull(s,name,secs,stem=None):
        s.clear(); s.say(2,'Re-section hull'); L=len(secs[0][1])
        for x,_ in secs: s.add(x)
        for i in range(2,L): s.say(4,'Specify where line'); s.say(2,'Specify where line'); s.say(0,'Re-section hull')
        for n,(x,rows) in enumerate(secs,1): s.section(n,rows)
        if stem: s.say(7); s.say(stem,'Re-section hull')
        return s.save(name) if name else None
    def statics(s,wl=None,disp=None,lcg=None,vcg=None,heel=None,pitch=None):
        """with disp: balances the hull (option 7); without: works the displacement out from the waterline (option 8). Gives the page of results"""
        s.main(); s.say(4,'Enter required option (0 - 8)')
        for k,v in (1,heel),(2,pitch),(3,disp),(4,lcg),(5,vcg),(6,wl):
            if v is not None: s.say(k,'nter required'); s.say(num(v),'Enter required option (0 - 8)')
        s.say(7 if disp is not None else 8,'Press any key'); t='\n'.join(text()); s.key('space'); s.until('(0 - 8)'); m='\n'.join(text()); s.main(); return t+'\n'+m
    def device(s,n,port=None,units=None):
        """configuration: graphics device n (4 is VGA, 9 a plotter) and units, not saved"""
        s.main(); s.say(5,'Graphics protocol')
        if port: s.say(11,'Port name'); s.say(port,'Enter selection')
        s.say(n,'Enter selection'); s.say(0,'length unit')
        s.say(units or '','data directory','length unit')
        for i in range(8):
            t='\n'.join(text())
            if 'Save these' in t: s.say('n'); time.sleep(.3); s.main(); return t
            s.key('Return'); time.sleep(.35)
    def ortho(s,n,sec='y',diag=0,angle=45,butt=0,wl=0):
        """drawing options 2 to 5; leaves the picture on the screen"""
        s.main(); s.say(3,'Enter option (0-5)'); s.say(n,'want sections'); s.say(sec); time.sleep(.3)
        if n!=4:
            s.say(diag); time.sleep(.2)
            if diag: s.say(angle); time.sleep(.2)
        if n in(2,5): s.say(butt); time.sleep(.2)
        if n in(2,3): s.say(wl)
        time.sleep(1.2)
