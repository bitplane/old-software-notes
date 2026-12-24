"""vf.py SCENE.py [film] - works CAD Vantage on the hidden display :241 like a person would. Runs on EMU_HOST. A scene is Python that uses these names."""
import json,os,signal,subprocess,sys,time
D=os.path.expanduser('~/tmp/cad-vantage-film'); os.environ['DISPLAY']=':241'; FILM='film' in sys.argv[2:]
X=subprocess.Popen(['xdotool','-'],stdin=subprocess.PIPE,text=True)
def x(s): X.stdin.write(s+'\n'); X.stdin.flush()
marks=[]; t0=time.time(); rec=None; pos=[450,600]
try: pos[:]=json.load(open(D+'/pos.json'))
except OSError: pass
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
def dbl(a,b,after=.3): move(a,b); x('click --repeat 2 --delay 90 1'); time.sleep(after)
def key(*k,after=.12):
    for i in k: x(f'key {i}'); time.sleep(after)
KEYS={' ':'space','.':'period',',':'comma','-':'minus',':':'colon','\\':'backslash','_':'underscore','/':'slash'}
def typ(s,gap=.07):
    for ch in str(s): x('key '+KEYS.get(ch,ch)); time.sleep(gap)
    time.sleep(.1)
def sel(s): key('Home','shift+End',after=.05); typ(s)
def fmt(v): return ('%.2f'%v).rstrip('0').rstrip('.')
# full screen: 0,0 is at 1,729 and a unit is 6.81 pixels; view() changes it after a zoom
V=[1.0,729.0,6.81]
def view(*v): V[:]=v; json.dump(V,open(D+'/view.json','w'))
def px(a,b): return V[0]+V[2]*a,V[1]-V[2]*b
def at(a,b,after=.25): click(*px(a,b),after=after)
def exact(a,b,near=None,after=.3):
    """a right click, then the numbers"""
    click(*(near or px(a,b)),button=3,after=.4); sel(fmt(a)); key('Tab',after=.05); sel(fmt(b)); wait(.1); key('Return',after=after)
MENU=dict(File=(18,60),Edit=(50,90),Draw=(85,120),View=(122,160),Options=(166,230),Help=(209,250))
def menu(m,y,after=.4): a,b=MENU[m]; click(a,37,after=.22); move(b,y,.3); wait(.08); click(b,y,after=after)
E=dict(undo=57,select=83,cut=100,copy=117,paste=134,delete=151,rotate=168,scale=185,change=202,list=219,clear=236)
O=dict(linecolor=57,linetype=74,linewidth=91,ttonly=117,font=134,angle=151,orient=168,just=185,pointcolor=211,pointtype=228,pointsize=245,selcolor=271,plotscale=288,cursor=305,snap=322,coords=339)
def edit(n): menu('Edit',E[n])
def opt(n): menu('Options',O[n],after=.5)
def val(n,v): opt(n); sel(v); wait(.25); key('Return',after=.25)
def color(n,col,row):
    opt(n); click(73+26*col,118+23.2*row); click(101,371,after=.3)
SNAP=dict(none=177,end=209,center=242,point=274)
def snap(n): opt('snap'); click(94,SNAP[n]); click(87,341,after=.25)
def ptype(i): opt('pointtype'); click(186,(197,226,254,282)[i]); click(227,332,after=.25)
def just(h,v): opt('just'); click(134,(156,191,227)[h]); click(139,(289,326,362)[v]); click(337,171,after=.25)
def font(name,style,size): opt('font'); wait(.2); typ(name); key('Tab'); typ(style); key('Tab'); typ(size); wait(.4); key('Return',after=.3)
def cmd(k): key('ctrl+'+k,after=.25)
def redraw(): menu('View',157)
def pick(a,b): cmd('e'); at(*a); at(*b,after=.4)
CH=dict(linecolor=(72,157),linetype=(72,189),linewidth=(72,221),font=(72,252),angle=(72,286),just=(242,189),pointcolor=(242,221))
def shot(n): subprocess.run(['import','-window','root','+dither','-colors','220',f'PNG8:{D}/shots/{n}.png'])
def record(n):
    global rec,t0; marks.clear()
    if FILM:
        os.makedirs(D+'/rec',exist_ok=True); log=open(f'{D}/rec/{n}.log','w')
        rec=subprocess.Popen(['ffmpeg','-y','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1024x768','-i',':241','-c:v','libx264','-preset','ultrafast','-threads','6','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{n}.mkv'],stdin=subprocess.DEVNULL,stderr=log)
        T=time.time()
        while time.time()-T<10 and 'Output #0' not in open(f'{D}/rec/{n}.log').read(): time.sleep(.02)
    t0=time.time()
def end(n):
    global rec; mark('end')
    if rec: time.sleep(.6); rec.send_signal(signal.SIGINT); rec.wait(); rec=None
    json.dump(marks,open(f'{D}/shots/{n}.json','w'))
    for (a,b),(c,d) in zip(marks,marks[1:]): print(f'{a:6s} {b:7.1f} {d-b:6.1f}')
if __name__=='__main__':
    os.makedirs(D+'/shots',exist_ok=True)
    try: exec(compile(open(sys.argv[1]).read(),sys.argv[1],'exec'))
    finally: json.dump(pos,open(D+'/pos.json','w')); X.stdin.close(); X.wait()
