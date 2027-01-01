import os,subprocess as sp,time
os.environ['DISPLAY']=':462'
W=os.path.expanduser('~/work/xtrkcad'); WORK=W+'/pfx/drive_c/work'
def x(*a): sp.run(['xdotool',*map(str,a)],check=True,timeout=10)
def sl(t=.35): time.sleep(t)
def P(ix,iy): return (round(34+12*ix), round(716-12*iy))
def mv(px,py): x('mousemove',px,py); sl(.12)
def click(px,py,b=1,t=.35): mv(px,py); x('mousedown',b); sl(.1); x('mouseup',b); sl(t)
def drag(a,b,btn=1,t=.5):
    mv(*a); x('mousedown',btn); sl(.6)
    mx=((a[0]+b[0])//2,(a[1]+b[1])//2); mv(*mx); mv(*b); sl(.25); x('mouseup',btn); sl(t)
def at(ix,iy,b=1,t=.35): click(*P(ix,iy),b,t)
def dr(a,b,btn=1,t=.5): drag(P(*a),P(*b),btn,t)
def key(*k,t=.35): x('key','--clearmodifiers',*k); sl(t)
def typ(s,t=.35): x('type','--clearmodifiers','--delay','40','--',s); sl(t)
def titles():
    r=sp.run(['bash','-c','for w in $(xdotool search --onlyvisible --name . 2>/dev/null); do echo "$w|$(xdotool getwindowname $w)|$(xdotool getwindowgeometry $w|tail -2|tr "\\n" " ")"; done'],capture_output=True,text=True,timeout=20)
    return [l.split('|') for l in r.stdout.splitlines() if l.count('|')>=2]
def main_title():
    for t in titles():
        if t[1].startswith('XTrkCad(1'): return t[1]
def shot(n,crop=None):
    a=['import','-window','root']+(['-crop',crop] if crop else [])+[W+'/shots/'+n+'.png']; sp.run(a,check=True,timeout=20)
def wait_title(sub,n=20):
    for i in range(n):
        if any(sub in t[1] for t in titles()): return True
        sl(.3)
    return False
def filedlg(path):
    sl(.8); key('Home'); key('shift+End'); typ(path); key('Return',t=1.5)
def menu(mx,my): click(mx,11,t=.7); click(mx+15,my,t=.8)
def new(): 
    key('Escape'); key('ctrl+n',t=1.0)
    if len([t for t in titles() if not t[1].startswith('XTrkCad(') and t[1] not in ('','XTrkCad Map','Default IME')])>0:
        key('n',t=.8)
def save(name):
    key('Escape'); key('ctrl+a'); filedlg('C:\\work\\'+name)
    ok=os.path.exists(WORK+'/'+name)
    print('saved' if ok else 'NOT SAVED', name, os.path.getsize(WORK+'/'+name) if ok else '')
def body(name):
    t=open(WORK+'/'+name,'rb').read().decode('cp1252').replace('\r','')
    return t.split('LAYERS ',1)[1] if 'LAYERS ' in t else t.split('VERSION 4\n',1)[1]
def straight(a,b): key('ctrl+g'); dr(a,b)
def mainw(): return [t for t in titles() if t[1].startswith('XTrkCad(1')][0][0]
def focus(): x('windowactivate',mainw()); sl(.3)
def save(name):
    key('Escape',t=.6); focus(); key('ctrl+a'); 
    if not wait_title('Save Tracks'): focus(); key('ctrl+a'); wait_title('Save Tracks')
    filedlg('C:\\work\\'+name)
    ok=os.path.exists(WORK+'/'+name)
    print('saved' if ok else 'NOT SAVED', name, os.path.getsize(WORK+'/'+name) if ok else '', [t[1] for t in titles()][:4])
LINES,ARC,CIRCLE,BOX,DEL=(610,49),(673,49),(718,49),(780,49),(830,49)
COL=dict(black=0,darkblue=1,steelblue=2,blue=4,green=14)
def palette(shape=LINES,color=0,width=0):
    if not [t for t in titles() if t[1]=='XTrkCad Draw']:
        focus(); key('ctrl+shift+d'); wait_title('XTrkCad Draw')
    w=[t for t in titles() if t[1]=='XTrkCad Draw'][0][0]; x('windowmove',w,600,40); sl(.5)
    click(*shape)
    click(731,73,t=.7); key('Home')
    for i in range(color): x('key','Down'); sl(.04)
    key('Tab',t=.5)
    click(805,75); key('Home'); key('shift+End'); typ(str(width)); key('Tab')
def pline(*pts):
    dr(pts[0],pts[1])
    for a,b in zip(pts[1:],pts[2:]): dr(a,b)
def closepal():
    if [t for t in titles() if t[1]=='XTrkCad Draw']: click(951,49,t=.6)
def save(name):
    closepal()
    for i in range(3):
        menu(14,82)
        if wait_title('Save Tracks',10): break
        key('Escape')
    filedlg('C:\\work\\'+name)
    ok=os.path.exists(WORK+'/'+name)
    print('saved' if ok else 'NOT SAVED', name, os.path.getsize(WORK+'/'+name) if ok else '', [t[1] for t in titles()][:4])
def extra(): return [t for t in titles() if not t[1].startswith('XTrkCad(') and t[1] not in ('','XTrkCad Map','Default IME','XTrkCad Draw')]
def new():
    closepal(); menu(14,31); sl(.5)
    if extra():
        print('new prompt',[t[1] for t in extra()]); key('n',t=1)
    if main_title()!='XTrkCad(1.1.2) - Untitled': print('NEW FAILED',main_title())
def font(name='Tahoma',size=72):
    focus(); menu(163,65); wait_title('Font'); sl(.6)
    click(100,138); key('Home'); key('shift+End'); typ(name); click(310,138); key('Home'); key('shift+End'); typ(str(size)); click(384,128,t=1)
TS=dict(small=(300,763),medium=(362,763),large=(439,763))
def textsize(size,pos=(20,20)):
    focus(); key("ctrl+shift+x",t=.8); at(*pos); sl(.6); click(*TS[size],t=.6); key("Escape",t=.6); key("Escape",t=.4)
def text(pos,s,size=None,t=.8):
    if size: textsize(size,pos)
    focus(); key("ctrl+shift+x",t=.8); at(*pos); sl(.6); typ(s,t=.5); key("Return",t=t)
def layer(k):
    closepal(); focus(); click(810,31,t=.6); key('Home')
    for i in range(k-1): x('key','Down'); sl(.06)
    key('Tab',t=.6)
def vis(k): click(855+20*(k-1),31,t=.6)
def edit(y): menu(46,y)
UNDO,CUT,COPY,PASTE,DELETE,SELALL,IMPORT,EXPORT,MOVELAYER=31,74,91,108,125,168,185,202,279
def select(): menu(118,52); sl(.4)
def describe(): menu(118,35)
def mod(k,a,b,btn=1):
    x('keydown',k); sl(.2); dr(a,b,btn); x('keyup',k); sl(.5)
def swing(pts,btn=3,shift=True):
    if shift: x('keydown','shift'); sl(.2)
    mv(*P(*pts[0])); x('mousedown',btn); sl(.7)
    for p in pts[1:]: mv(*P(*p)); sl(.6)
    x('mouseup',btn); sl(.4)
    if shift: x('keyup','shift'); sl(.4)
def loadlib(f):
    menu(14,99); wait_title('Parameter Files'); sl(.6); click(838,457,t=1.2); filedlg('C:\\XTRK\\params\\'+f); sl(1); click(838,387,t=1)
