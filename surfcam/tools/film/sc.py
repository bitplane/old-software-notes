"""sc.py SCENE... [film] - plays scenes from film/scenes.txt on the hidden display :351 at hand speed. With 'film' it records each scene to rec/. Runs on brett.
A scene starts with '== NAME'. Its lines are 'mark|words'. '(' and ')' as marks enclose what is cut out."""
import json,os,signal,subprocess,sys,time
D=os.path.expanduser('~/tmp/surfcam-film'); os.environ['DISPLAY']=':351'; A=sys.argv[1:]; FILM='film' in A; A=[a for a in A if a!='film']
X=subprocess.Popen(['xdotool','-'],stdin=subprocess.PIPE,text=True)
def x(s): X.stdin.write(s+'\n'); X.stdin.flush()
pos=[1020,100]; marks=[]; t0=0; rec=None; gap=.055; iso=json.load(open(D+'/iso.json')) if os.path.exists(D+'/iso.json') else [.32205,204,507]
def move(a,b,t=None):
    a,b=round(a),round(b); p,q=pos; d=((a-p)**2+(b-q)**2)**.5
    if d<1: return
    t=t or min(.2+d/1500,.65); n=max(3,int(t*60)); T=time.time()
    for i in range(1,n+1):
        u=i/n; u=u*u*(3-2*u); x(f'mousemove {round(p+(a-p)*u)} {round(q+(b-q)*u)}'); time.sleep(max(0,T+t*i/n-time.time()))
    pos[:]=[a,b]; time.sleep(.07)
def click(a,b): move(a,b); x('mousedown 1'); time.sleep(.07); x('mouseup 1'); time.sleep(.25)
def key(k,after=.13): x('key '+k); time.sleep(after)
KEYS={' ':'space','.':'period','-':'minus',':':'colon','\\':'backslash','_':'underscore'}
def typ(s,g=None):
    for ch in s: x('key '+KEYS.get(ch,ch)); time.sleep(g or gap)
    time.sleep(.08)
def world(X_,Y,Z):
    S,A_,B=iso; k=S*102.4; return A_+k*.7071*(X_+Y),B-k*(.4082*(Y-X_)+.8165*Z)
def do(w):
    global gap,iso
    c,_,v=w.partition(':')
    if c=='w': time.sleep(float(v))
    elif c=='G': gap=float(v)
    elif c=='k': key(v)
    elif c=='t': typ(v)
    elif c=='m': move(*map(float,v.split(',')))
    elif c=='M': a,b,t=map(float,v.split(',')); move(a,b,t)
    elif c=='d': a,b=map(float,v.split(',')); move(a,b); x('click --repeat 2 --delay 80 1'); time.sleep(.3)
    elif c=='g':
        key('Escape',.25)
        for ch in v: key(ch,.36)
    elif c in('view','cview','lay'): key('Escape',.2); click(45,dict(view=632,cview=652,lay=672)[c]); time.sleep(.4); typ(v,.12); key('Return',.5)
    elif c=='col': click(45,616); time.sleep(.45); click(224,169+int(v)*23); time.sleep(.35)
    elif c=='P':
        key('k',.45)
        for i,q in enumerate(v.split(',')):
            if i: key('Tab',.08)
            typ(q)
        time.sleep(.1); key('Return',.3)
    elif c=='I': iso=[float(q) for q in v.split(',')]; json.dump(iso,open(D+'/iso.json','w'))
    elif c=='i': click(*world(*map(float,v.split(',')))); time.sleep(.2)
    elif c=='im': move(*world(*map(float,v.split(','))))
    elif c=='R':
        p,q=v.split(':'); click(*map(float,p.split(','))); key('End',.05)
        for _ in range(9): key('BackSpace',.03)
        typ(q,.12)
    elif c=='shot': subprocess.run(['import','-window','root',f'PNG24:{D}/shots/{v}.png'])
    elif ',' in w and not v: click(*map(float,w.split(',')))
    else: raise SystemExit('what is '+w)
def scene(n,rows):
    global rec,t0; marks.clear()
    if FILM:
        log=open(f'{D}/rec/{n}.log','w')
        rec=subprocess.Popen(['ffmpeg','-y','-thread_queue_size','512','-f','x11grab','-framerate','30','-video_size','1024x768','-i',':351','-c:v','libx264','-preset','ultrafast','-threads','6','-crf','4','-pix_fmt','yuv444p',f'{D}/rec/{n}.mkv'],stdin=subprocess.DEVNULL,stderr=log); T=time.time()
        while time.time()-T<10 and 'Output #0' not in open(f'{D}/rec/{n}.log').read(): time.sleep(.02)
    t0=time.time(); pics=[]
    for m,w in rows:
        marks.append((m,round(time.time()-t0,3)))
        for q in w.split(): do(q)
        if not FILM and m not in '()': p=f'{D}/shots/q{len(pics):02d}.png'; subprocess.run(['import','-window','root','-resize','512x',f'PNG24:{p}']); pics.append((m,p))
    marks.append(('end',round(time.time()-t0,3)))
    if rec: time.sleep(.6); rec.send_signal(signal.SIGINT); rec.wait(); rec=None
    json.dump(marks,open(f'{D}/shots/{"" if FILM else "try-"}{n}.json','w'))
    print(n,'  '.join(f'{a} {d-b:.1f}' for (a,b),(c,d) in zip(marks,marks[1:])),flush=True)
    if pics: subprocess.run(['montage']+[z for m,p in pics for z in('-label',m,p)]+['-tile','4x','-geometry','+3+3',f'PNG24:{D}/shots/{n}-sheet.png'])
S={}; 
for l in open(D+'/film/scenes.txt'):
    l=l.rstrip('\n')
    if l.startswith('== '): cur=S.setdefault(l[3:].strip(),[])
    elif l and l[0]!='#': m,_,w=l.partition('|'); cur.append((m,w))
try:
    for a in A: scene(a,S[a])
finally: X.stdin.close(); X.wait()
