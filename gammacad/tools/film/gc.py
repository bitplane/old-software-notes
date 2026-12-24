"""gc.py SCENE.py [film] - works GammaCAD on the hidden display :221 like a person would.. A scene is Python that uses these names."""
import json,os,signal,subprocess,sys,time
D=os.path.expanduser('~/tmp/gammacad-film'); os.environ['DISPLAY']=':221'; FILM='film' in sys.argv[2:]
X=subprocess.Popen(['xdotool','-'],stdin=subprocess.PIPE,text=True)
def x(s): X.stdin.write(s+'\n'); X.stdin.flush()
pos=[512,400]; marks=[]; t0=time.time(); rec=None
def wait(s): time.sleep(s)
def mark(n): marks.append((n,round(time.time()-t0,3)))
def move(a,b,t=None):
    a,b=round(a),round(b); p,q=pos; d=((a-p)**2+(b-q)**2)**.5
    if d<1: return
    t=t or min(.18+d/1700,.6); n=max(3,int(t*60)); T=time.time()
    for i in range(1,n+1):
        u=i/n; u=u*u*(3-2*u); x(f'mousemove {round(p+(a-p)*u)} {round(q+(b-q)*u)}'); time.sleep(max(0,T+t*i/n-time.time()))
    pos[:]=[a,b]; time.sleep(.06)
def click(a,b,button=1,after=.22): move(a,b); x(f'mousedown {button}'); time.sleep(.06); x(f'mouseup {button}'); time.sleep(after)
def drag(a,b,c,d): move(a,b); x('mousedown 1'); time.sleep(.12); move(c,d,.55); time.sleep(.1); x('mouseup 1'); time.sleep(.3)
def key(*k,after=.12):
    for i in k: x(f'key {i}'); time.sleep(after)
KEYS={' ':'space','.':'period',',':'comma','-':'minus',':':'colon','\\':'backslash','_':'underscore','/':'slash'}
def typ(s,gap=.07):
    for ch in s: x('key '+KEYS.get(ch,ch)); time.sleep(gap)
    time.sleep(.1)
# the drawing: SX,SY pixels of 0,0 and S pixels a unit
V=[48.0,735.0,58.3]
def view(sx,sy,s): V[:]=[sx,sy,s]; json.dump(V,open(D+'/view.json','w'))
def px(a,b): return V[0]+V[2]*a,V[1]-V[2]*b
def at(a,b,after=.22): click(*px(a,b),after=after)
def exact(a,b,near=None):
    """a right click, then the numbers"""
    click(*(near or px(a,b)),button=3,after=.55); typ(str(a)); key('Tab'); typ(str(b)); wait(.15); key('Return',after=.3)
MENU=dict(File=15,Edit=46,Modify=85,Draw=127,View=165,Snaps=204,Options=252)
def menu(m,y,x2=None,y2=None,x3=None,y3=None,after=.35):
    click(MENU[m],37,after=.25); move(MENU[m]+20,y,.35)
    if x2 is None: click(MENU[m]+20,y,after=after); return
    click(MENU[m]+20,y,after=.3); move(x2,y,.2)
    if x3 is None: click(x2,y2,after=after); return
    click(x2,y2,after=.3); move(x3,y2,.2); click(x3,y3,after=after)
def esc(n=1): key(*['Escape']*n)
def shot(n): subprocess.run(['import','-window','root',f'PNG24:{D}/shots/{n}.png'])
def record(n):
    global rec,t0; marks.clear()
    if FILM:
        os.makedirs(D+'/rec',exist_ok=True); log=open(f'{D}/rec/{n}.log','w')
        rec=subprocess.Popen(['ffmpeg','-y','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1024x768','-i',':221','-c:v','libx264','-preset','ultrafast','-threads','6','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{n}.mkv'],stdin=subprocess.DEVNULL,stderr=log)
        T=time.time()
        while time.time()-T<10 and 'Output #0' not in open(f'{D}/rec/{n}.log').read(): time.sleep(.02)
    t0=time.time()
def end(n):
    global rec; mark('end')
    if rec: time.sleep(.6); rec.send_signal(signal.SIGINT); rec.wait(); rec=None
    json.dump(marks,open(f'{D}/shots/{n}.json','w'))
    for (a,b),(c,d) in zip(marks,marks[1:]): print(f'{a:14s} {b:7.1f} {d-b:6.1f}')
def pick(row,col):
    """a colour in the colour box, then OK"""
    click(109+26*col,151+23*row); click(135,402,after=.3)
BLACK,GREY,SILVER,RED,GREEN,BROWN,CREAM,GOLD=(5,0),(5,3),(5,5),(3,0),(3,3),(4,1),(0,1),(1,1)
def colour(c): click(481,63,after=.5); pick(*c)          # the colour button, inside a drawing command
def width(w): click(529,63,after=.5); typ(str(w)); key('Return',after=.3)
def line(): click(270,63,after=.3)
def arc(): click(294,63,after=.3)
def circle(): click(318,63,after=.3)
def ellipse(): menu('Draw',108)
def rect(): menu('Draw',210)
def fill(): menu('Draw',227)
def poly(): menu('Draw',193,400,210)
def snap(n): click(19,{'none':130,'grid':154,'mid':178,'end':203,'centre':227}[n])
if os.path.exists(D+'/view.json'): V[:]=json.load(open(D+'/view.json'))
if __name__=='__main__':
    try: exec(compile(open(sys.argv[1]).read(),sys.argv[1],'exec'))
    finally: X.stdin.close(); X.wait()
