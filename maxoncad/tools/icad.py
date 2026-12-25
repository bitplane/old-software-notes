"""icad.py - MaxonCAD 2.5: menus and text on its screen"""
import amiga
from amiga import *
class Problem(Exception): pass
class Icad(Hand):
    def words(s,box=(0,0,640,512)): return read(None,box)
    def find(s,t,box=(0,0,640,512),exact=False):
        for w,x,y,c in s.words(box):
            if (w.strip()==t if exact else t in w): return x+w.index(t)*8+4*len(t),y+4*amiga.K2
    def menu(s,top,item=None,sub=None,shot=None,go=True):
        """holds the right button, walks to the command, and lets go there. go=False lets go outside"""
        bar={'Zeichnung':20,'Ebene':110,'Symbole':170,'Zeichnen':245,'Bemaßung':322,'Bearbeiten':407,'Hilfen':486,'Einstellen':565}
        s.sync(); s.move(bar[top],4); s.down(3); time.sleep(.35)
        try:
            if item:
                p=s.find(item)
                if not p: raise Problem(f'no {item} in {top}: '+str([w[0] for w in s.words()][:40]))
                s.move(bar[top],p[1],1,0); s.move(p[0],p[1],1,0); time.sleep(.35)
                if sub:
                    q=s.find(sub)
                    if not q: raise Problem(f'no {sub} in {item}: '+str([w[0] for w in s.words()][:60]))
                    s.move(q[0],p[1],1,0); s.move(q[0],q[1],.8,0); time.sleep(.35)
            if shot: shot()
            if not go: s.move(300,480); time.sleep(.2)
        finally: s.up(3); time.sleep(.3)
    def load(s,name,path='beispiele',wait=3):
        """closes every drawing and loads one by its name"""
        s.closeall()
        s.menu('Zeichnung','Zeichnung laden')
        for _ in range(20):
            if s.find('Abbruch'): break
            time.sleep(.3)
        for y,t in((308,path),(336,name)):
            s.click(330,y); s.key('Alt_R+x') if 0 else None
            s.key('Super_R+x'); s.type(t); s.key('Return'); time.sleep(.3)
        if s.find('Abbruch'): s.click(221,382)
        time.sleep(wait)
    def big(s,name):
        """makes the window of a drawing as large as it goes"""
        w=[p for p in s.words((0,20,548,512)) if name[:9]+' |' in p[0] or name in p[0]]
        if w and w[0][1]>50: s.click(w[0][1]+212,w[0][2]+8); time.sleep(1)
    def close(s,*a):
        super().close()
    def closeall(s):
        """closes every drawing window, without keeping anything"""
        for _ in range(6):
            w=[p for p in s.words((0,20,548,512)) if ' | ' in p[0] or '.mcdra' in p[0]]
            if not w: return
            w=max(w,key=lambda p:p[2]); s.click(w[1]-20,w[2]+8); time.sleep(.8)
            p=s.find('Schließen') or s.find('schließen') or s.find('Ja',exact=True) or s.find('Ende',exact=True)
            if s.find('Zurück') or p: shot('closing'); print([w[0] for w in s.words((0,0,340,170))]); s.click(*(p or s.find('Nein'))); time.sleep(.6)
    def shut(s):
        """closes whatever box is open"""
        for t in('Abbruch','Ok','OK','Cancel'):
            p=s.find(t,exact=True)
            if p: s.click(*p); time.sleep(.4); return t
    def find(s,t,box=(0,0,640,512),exact=False,miss=None):
        """where a text is on the screen. Letters under the pointer may be missing (up to miss of them)"""
        ws=s.words(box)
        for w,x,y,c in ws:
            if (w.strip()==t if exact else t in w): return x+w.index(t)*8+4*len(t),y+4*amiga.K2
        if exact or len(t)<5: return None
        rows={}
        for w,x,y,c in ws:
            for i,ch in enumerate(w):
                if ch!=' ': rows.setdefault(y,{})[x+8*i]=ch
        best=None
        for y,r in rows.items():
            for x0 in {x-8*i for x in r for i in range(3)}:
                g=[r.get(x0+8*i,' ') for i in range(len(t))]; bad=sum(a!=' ' and a!=b for a,b in zip(g,t)); mis=sum(a==' '!=b for a,b in zip(g,t))
                if not bad and mis<=(miss or 4) and mis<len(t)/2 and (best is None or mis<best[0]): best=(mis,x0+4*len(t),y+4*amiga.K2)
        return best and best[1:]
    def quit(s):
        s.menu('Zeichnung','MaxonCAD beenden'); time.sleep(2)
        shot('quit'); print([w[0] for w in s.words()][:14])
    def restart(s):
        """leaves the program (drawings are lost) and starts it again"""
        s.shut(); s.menu('Zeichnung','MaxonCAD beenden'); time.sleep(1.5); p=s.find('Ende',exact=True)
        if p: s.click(*p)
        for _ in range(30):
            time.sleep(.4)
            if s.find('Amiga Workbench'): break
        s.goto(150,90); s.pause()
        for _ in range(2): s.down(); time.sleep(.06); s.up(); time.sleep(.09)
        for _ in range(60):
            time.sleep(.5); p=s.find('OK')
            if p: break
        shot('restart'); s.click(*p); time.sleep(.5)
    def new(s,name=None):
        """closes every drawing and starts a new one"""
        s.closeall(); s.menu('Zeichnung','Neue Zeichnung'); time.sleep(1)
        if name: s.key('Super_R+x'); s.type(name); s.key('Return'); time.sleep(.3)
        p=s.find('OK',exact=True); p and s.click(*p); time.sleep(1.2)
    def typed(s,t,box):
        """types into the field that was just clicked, and reads it back; types it again if a key got lost"""
        import re
        for n in range(5):
            s.key('Super_R+x'); s.type(str(t)); time.sleep(.15)
            for _ in range(3):
                w=[re.sub(r'^[A-Z]:','',p[0]).split() for p in read(None,box)]; w=[q[0] for q in w if q]
                if str(t) in w: return
                time.sleep(.2)
            print('typed',t,'but the field says',w,'- again',flush=True)
        raise Problem(f'cannot type {t}')
    def pt(s,x=None,y=None,r=None,w=None):
        """types a point into the number fields. The pointer stays left of the numbers, so they can be read"""
        for v,a,b in((x,52,52),(y,172,52),(r,52,70),(w,172,70)):
            if v is not None: s.click(a,b); s.typed(v,(a-14,b-10,a+90,b+8))
        s.key('Return'); time.sleep(.3)
    def status(s): return ' '.join(w[0].strip() for w in s.words((0,40,548,82)))
    def xy(s):
        """the numbers in the X and Y fields"""
        time.sleep(.35); w=read(None,(20,40,262,60)); import re
        return [float(n) for p in w for n in re.findall(r'-?\d+\.\d+',p[0])]
    def fine(s):
        """shows numbers to a thousandth"""
        s.menu('Hilfen','Zahlenformat'); time.sleep(1); s.click(*s.find('.001',exact=True)); s.click(*s.find('OK',exact=True)); time.sleep(.5)
    def start(s):
        """starts the program from a freshly booted Workbench (the drawers are opened with the mouse)"""
        def dbl(x,y):
            s.goto(x,y); s.pause()
            for _ in range(2): s.down(); time.sleep(.06); s.up(); time.sleep(.09)
        dbl(44,107); time.sleep(3); s.drag(441,75,441,113); time.sleep(.8); dbl(107,118); time.sleep(3); dbl(150,90)
        for _ in range(60):
            time.sleep(.5); p=s.find('OK')
            if p: break
        else: raise Problem('no title box')
        s.click(*p); time.sleep(.5)
    def zoom(s,x,y,x2,y2):
        """zooms to the middle of an area of the screen: the program asks for its middle, then for its size"""
        s.goto((x+x2)/2,(y+y2)/2); s.type('z'); time.sleep(.3); s.click((x+x2)/2,(y+y2)/2); s.click(x2,y2); time.sleep(1.2)
    def map(s):
        """how the screen's points relate to the numbers shown: (x0, mm per pixel, y0, mm per pixel)"""
        s.goto(60,130); a=s.xy(); s.goto(500,470); b=s.xy(); kx=(b[0]-a[0])/440; ky=(b[1]-a[1])/340
        return a[0]-60*kx,kx,a[1]-130*ky,ky
    def show(s,x,y):
        """goes to a place given in the numbers shown"""
        m=s.map(); p=((x-m[0])/m[1],(y-m[2])/m[3]); s.goto(*p); return p
    def yes(s,wait=5):
        p=s.find('Nein',exact=True) and s.find('Ja',exact=True)
        if p: s.click(*p); time.sleep(wait)
    def say(s):
        """the prompt at the right end of the number fields"""
        w=read(None,(266,58,532,82)); return w[0][0].strip() if w else ''
    def look(s): s.m=s.map(); return s.m
    def at(s,x,y): m=s.m; return (x-m[0])/m[1],(y-m[2])/m[3]
    def do(s,k,*c,quiet=False):
        """a two-letter command, then places in millimetres, words to type, or keys such as <Return>"""
        X,Y=s.x,s.y
        if not(25<(X or 0)<520 and 95<(Y or 0)<480): s.goto(500,470)
        if k: s.type(k)
        time.sleep(.3); L=[s.say()]
        for p in c:
            if isinstance(p,str): s.key(p[1:-1]) if p[0]=='<' else s.type(p)
            else: s.click(*s.at(*p))
            time.sleep(.3); L.append(s.say())
        if not quiet: print(k,L)
        return L
    def ex(s,*v):
        """types into the extra fields at the right (N:, R:, D:, L:, T:), and Return after each"""
        for i,t in enumerate(v):
            if t is None: continue
            s.click(330+115*i,51); s.key('Super_R+x'); s.type(str(t)); s.key('Return'); time.sleep(.4)
        return s.status()
