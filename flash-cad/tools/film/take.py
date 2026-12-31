"""take.py PART... : drives FLASH! CAD in my DOSBox-X and keeps a still after every key press (run in tools/box).
PARTS: prep start cake candles copy text view save again.  Stills go to ../raw, the log to ../raw/log.jsonl."""
import sys,os,json,time,shutil,subprocess
from fl import *
import fl
RAW=W+'/raw'; LOG=RAW+'/log.jsonl'; FL=W+'/hd/FLASH!'
line=None; cur=None; idx=0
LABEL={'Return':'Enter','period':'.','Home':'Home','Left':'left','Right':'right','Up':'up','Down':'down',
       '76':'F10','F1':'F1','F2':'F2','Escape':'Esc'}
def frame(k,clicked=False,note=None):
    global idx
    grab().save(RAW+'/%05d.png'%idx,compress_level=1)
    open(LOG,'a').write(json.dumps(dict(f=idx,line=line,k=k,cur=cur,click=clicked))+'\n'); idx+=1
def say(i):
    global line; line=i; print(i,flush=True)
def K(k,wait=.12,still=True):
    global cur
    xd('key','--delay','90',k); time.sleep(wait)
    lab=LABEL.get(k,k)
    if k in ('Left','Right'): 
        if cur: cur[0]+=8 if k=='Right' else -8
    elif k in ('Up','Down'):
        if cur: cur[1]+=5.8 if k=='Down' else -5.8
    else: settle(.15)
    if k=='Home': cur=[317,177]
    if still: frame(lab, k=='Return')
def go(x,y):
    K('Home')
    n=int(round((x-317)/8)); m=int(round((y-180)/5.8))
    a,b=abs(n),abs(m)
    for i in range(max(a,b)):
        if i<a: K('Right' if n>0 else 'Left',.02)
        if i<b: K('Down' if m>0 else 'Up',.02)
def click(x=None,y=None):
    if x is not None: go(x,y)
    K('Return',.5)
def typ(s):
    for c in s: K({'.':'period','-':'minus',' ':'space'}.get(c,c),.1)
def num(s,w=.6):
    typ(s); K('Return',w)
def f10(x,y):
    global cur
    K('76',.5); num(str(x),.4); num(str(y),.8); cur=None
def menu(x,y): K('1',.7); click(x,y)
def leave():
    K('period',.4); K('period',.6)
def look(k='',n=1):
    time.sleep(.4); settle(.2); frame(k)
def window(a=(149,58),b=(493,302)):
    click(*a); click(*b)
def colour(n): click([228,253,279,305,330,357][n-1],7)
def block(z,h):
    menu(266,304)
    if z is not None:
        click(54,343); num(str(z),.8)
    click(112,343); num(str(h),.8)
    window(); look()
def polygon(sides):
    menu(160,208)
    if sides:
        click(112,343); num(str(sides),.8)

def launch(film=False):
    """from the DOS prompt into the program: name prompt, shareware notice, manual"""
    typ_dos_film('cd \\flash!',film); typ_dos_film('flash!',film); time.sleep(6); settle(.3); frame('')
    K('Return',1.5); K('Escape',2); time.sleep(2); settle(.5); look()
def typ_dos_film(s,film):
    for c in s:
        xd('type','--delay','60','--',c); time.sleep(.06)
        if film: frame(c)
    K('Return',1.0,still=film)

def prep():
    """install again (it puts the settings back as delivered) and keep a copy"""
    stop(); subprocess.run(['bash',W+'/s/start.sh'],check=True)
    typ_dos('d:'); typ_dos('cd flashcad'); typ_dos('install c'); time.sleep(8); key('space',2); key('space',3)
    stop()
    for f in ('MEMORY.TMP','TABLE1.TMP','NINETY.DGB'):
        if os.path.exists(FL+'/'+f): os.remove(FL+'/'+f)
    subprocess.run(['cp','-a',W+'/hd/.',W+'/hd.clean'],check=True)
def start():
    subprocess.run(['bash',W+'/s/start.sh'],check=True)
    typ_dos('cd \\flash!'); typ_dos('flash!'); time.sleep(6); key('Return',1.5); key('Escape',2); time.sleep(3)
    key('Escape',1); time.sleep(7); settle(.5); shot('start')

def cake():
    say('intro'); look()
    say('colour'); colour(6)
    say('tier1'); polygon(12); say('tier1b'); click(317,180); f10(8,0); leave()
    say('block1'); block(None,4); say('grouped'); look(); leave()
    say('tier2'); colour(5); polygon(None); click(317,180); f10(6,0); leave(); say('block2'); block(4,4); leave()
    say('tier3'); colour(1); polygon(None); click(317,180); f10(4,0); leave(); block(8,4); leave()
def radial():
    menu(55,128); window((269,93),(373,139)); click(317,180); click(54,343); num('9',1.0); look(); leave()
def candles():
    say('candle'); colour(2); polygon(6); click(317,139); K('Right',.3); K('Return',.5); leave()
    say('radial'); look(); say('radial2'); radial()
    say('wax'); block(12,3); leave()
    say('flame'); colour(3); polygon(4); click(317,139); K('Up',.3); K('Return',.5); leave(); say('flame2'); radial(); block(15,1); leave()
def cherry():
    say('cherry'); colour(2); polygon(6); click(317,278); K('Right',.3); K('Return',.5); leave(); block(4,1); leave()
def copy():
    say('copy'); K('5',.8); say('copy'); menu(266,96); click(325,278); K('Return',.6)
    for dx,dy in ((7,7),(-7,7),(-7,-7)):
        say('copy2' if dy==7 and dx==7 else 'copy3'); f10(dx,dy); look()
    leave()

def text():
    say('zoom'); K('Home'); K('2',1.2); look()
    say('dim'); menu(55,192); click(590,343); click(335,272); look(); K('period',.6); leave(); colour(3)
    menu(481,192); click(112,343); go(204,175); K('9',.4); K('Return',.5); f10(16,0); K('9',.4); click(320,305); look(); leave()
    say('dim2'); look()
    say('text'); menu(55,192); click(232,70); typ('NINETY'); K('Return',.8); leave(); look()
def eye():
    menu(160,224); click(54,343); click(320,281); say('view2'); num('22',.8); num('-32',1.0); look(); leave()
def f2():
    K('F2',3); time.sleep(2); look('F2')
def view():
    say('view'); go(317,40); K('2',1.2); look(); eye()
    say('f2'); f2()
    say('there'); look()
def save():
    say('save'); K('6',1.5); menu(160,256); click(52,348); typ('NINETY'); K('Return',1); typ('birthday cake'); K('Return',2.5); look()
    say('saved'); look()
def restart():
    say('quit'); menu(587,288); time.sleep(1.5); look()
    typ_dos_film('flash!',True); time.sleep(6); settle(.4); frame(''); K('Return',1.5); K('Escape',2); time.sleep(3); settle(.5)
    if grab().getpixel((8,120))!=(0,0,0): K('Escape',2); time.sleep(6); settle(.5)
    look()
def wipe():
    say('wipe'); menu(266,64); click(232,343); click(352,343); look(); click(592,343); time.sleep(1); look()
def load():
    say('load'); K('5',.8); menu(55,256); click(52,343); typ('NINETY'); K('Return',2); time.sleep(1); look()
    say('loaded'); K('67',1); time.sleep(5); look('F1')
def again():
    say('view3'); K('6',2); f2()
    say('end'); look()
PARTS=dict(prep=prep,start=start,cake=cake,candles=candles,cherry=cherry,copy=copy,text=text,view=view,save=save,restart=restart,wipe=wipe,load=load,again=again)
if __name__=='__main__':
    idx=len(open(LOG).read().split('\n'))-1 if os.path.exists(LOG) else 0
    for p in sys.argv[1:]: PARTS[p](); print('done',p,idx,flush=True)
    shot('now')
