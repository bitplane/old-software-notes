"""dc.py SCENE.py [film] - works DesignCAD on the hidden display :261 like a person would. Runs on the machine with the display. A scene is Python that uses these names."""
import json,os,signal,subprocess,sys,time
D=os.path.expanduser('~/tmp/designcad-film'); os.environ['DISPLAY']=':261'; FILM='film' in sys.argv[2:]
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
def dbl(a,b,after=.25): move(a,b); x('click --repeat 2 --delay 90 1'); time.sleep(after)
def rc(a,b,after=.25): click(a,b,button=3,after=after)
def drag(a,b,c,d): move(a,b); x('mousedown 1'); time.sleep(.12); move(c,d,.55); time.sleep(.1); x('mouseup 1'); time.sleep(.3)
def key(*k,after=.12):
    for i in k: x(f'key {i}'); time.sleep(after)
KEYS={' ':'space','.':'period',',':'comma','-':'minus',':':'colon','\\':'backslash','_':'underscore','/':'slash'}
def typ(s,gap=.07):
    for ch in s: x('key '+KEYS.get(ch,ch)); time.sleep(gap)
    time.sleep(.1)
# the drawing: SX,SY pixels of 0,0 and S pixels a unit
V=[116.0,716.0,8.0]
def view(sx,sy,s): V[:]=[sx,sy,s]; json.dump(V,open(D+'/view.json','w'))
def px(a,b): return V[0]+V[2]*a,V[1]-V[2]*b
def at(a,b,after=.22,button=1): click(*px(a,b),button=button,after=after)
def grav(a,b,after=.25): click(*px(a,b),button=3,after=after)
def exact(a,b,c=None):
    """a typed point: colon, then the numbers"""
    key('colon',after=.45); typ(str(a)); key('Tab'); typ(str(b))
    if c is not None: key('Tab'); typ(str(c))
    key('Return',after=.3)
def esc(n=1): key(*['Escape']*n)
def shot(n): subprocess.run(['import','-window','root',f'PNG24:{D}/shots/{n}.png'])
def record(n):
    global rec,t0; marks.clear()
    if FILM:
        os.makedirs(D+'/rec',exist_ok=True); log=open(f'{D}/rec/{n}.log','w')
        rec=subprocess.Popen(['ffmpeg','-y','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1024x768','-i',':261','-c:v','libx264','-preset','ultrafast','-threads','6','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{n}.mkv'],stdin=subprocess.DEVNULL,stderr=log)
        T=time.time()
        while time.time()-T<10 and 'Output #0' not in open(f'{D}/rec/{n}.log').read(): time.sleep(.02)
    t0=time.time()
def end(n):
    global rec; mark('end')
    if rec: time.sleep(.6); rec.send_signal(signal.SIGINT); rec.wait(); rec=None
    json.dump(marks,open(f'{D}/shots/{n}.json','w'))
    for (a,b),(c,d) in zip(marks,marks[1:]): print(f'{a:14s} {b:7.1f} {d-b:6.1f}')
if os.path.exists(D+'/view.json'): V[:]=json.load(open(D+'/view.json'))
if __name__=='__main__':
    try: exec(compile(open(sys.argv[1]).read(),sys.argv[1],'exec'))
    finally: X.stdin.close(); X.wait()
