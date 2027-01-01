import os,subprocess,time,signal,glob
W=os.path.expanduser('~/work/inquire-design'); os.chdir(W); os.environ['DISPLAY']=':460'
def sh(*a): return subprocess.run(a,capture_output=True,text=True).stdout.strip()
def w(t): time.sleep(t)
def c(x,y,t=.5): sh('xdotool','mousemove',str(x),str(y)); w(.25); sh('xdotool','mousedown','1'); w(.15); sh('xdotool','mouseup','1'); w(t)
def k(*a,t=.5):
    for x in a: sh('xdotool','key',x); w(.15)
    w(t)
def typ(s,t=.4): sh('xdotool','type','--delay','40','--',s); w(t)
def drag(x1,y1,x2,y2,n=6):
    sh('xdotool','mousemove',str(x1),str(y1)); w(.4); sh('xdotool','mousedown','1')
    for i in range(1,n+1): w(.15); sh('xdotool','mousemove',str(x1+(x2-x1)*i//n),str(y1+(y2-y1)*i//n))
    w(.3); sh('xdotool','mouseup','1'); w(.8)
def shot(n,crop=None,scale=None):
    a=['import','-window','root']
    if crop: a+=['-crop',crop,'+repage']
    if scale: a+=['-resize',scale]
    sh(*a,'shots/%s.png'%n)
def win(name): return sh('xdotool','search','--onlyvisible','--name',name).split()
def title():
    for i in win('Inquire Design'):
        n=sh('xdotool','getwindowname',i)
        if n.endswith('Inquire Design') or n.startswith('Inquire Design'): return n
    return ''
def reminder():
    if not win('Reminder'): return False
    print('  reminder at',time.strftime('%X'),flush=True)
    i=win('Reminder')[0]
    sh('import','-window','root','-crop','100x14+527+562','+repage','/dev/shm/rem460.png')
    r=subprocess.run(['compare','-metric','AE','-fuzz','10%','/dev/shm/rem460.png','s/continue-left.png','null:'],capture_output=True,text=True).stderr.split()[0]
    c(576 if float(r)<60 else 703,568,1)
    return True
def tree(root):
    ch={}
    for p in filter(str.isdigit,os.listdir('/proc')):
        try: s=open('/proc/%s/stat'%p).read().rsplit(')',1)[1].split()
        except Exception: continue
        ch.setdefault(int(s[1]),[]).append(int(p))
    out=[];q=[root]
    while q:
        x=q.pop(); out.append(x); q+=ch.get(x,[])
    return out
def app():
    try: return int(open('pid.app').read())
    except Exception: return 0
def sig(s):
    if app():
        for p in tree(app()):
            try: os.kill(p,s)
            except ProcessLookupError: pass
def resume(): sig(signal.SIGCONT)
def pause(): sig(signal.SIGSTOP)
def place():
    i=win('Inquire Design')
    m=[x for x in i if sh('xdotool','getwindowname',x).endswith('Inquire Design')]
    if m: sh('xdotool','windowmove',m[0],'0','0'); sh('xdotool','windowsize',m[0],'900','600'); w(1.5)

def shape(idx,coarse=True,ok=True):
    reminder(); k('alt+t','h',t=2.5); reminder()
    c(266,127,.3)
    for i in range(idx): sh('xdotool','key','Down'); w(.06)
    w(.5)
    if coarse is not None:
        c(528,420,.3); k('Home' if coarse else 'End',t=.5)
    if ok: c(321,479,2.5)
def view(l): reminder(); k('alt+v',t=.6); k(l,t=1.2)

def selall(): reminder(); k('Escape',t=.2); k('alt+t',t=.4); k('s',t=.4); k('a',t=1)
def sel(y): reminder(); k('Escape',t=.2); k('alt+t',t=.5); k('s',t=.8); c(300,y,1.5)
def field(text): k('End'); k('shift+Home'); typ(text)
def save(name):
    reminder(); k('Escape',t=.2); k('ctrl+a',t=1.8); field('C:\\d\\'+name); k('Return',t=2.5)
    if win('Warning'): k('y',t=2)
    return title()
def new():
    reminder(); k('Escape',t=.3); k('ctrl+n',t=1.2)
    if win('Building'): k('n',t=1.2)
def opn(name):
    reminder(); k('Escape',t=.3); k('ctrl+o',t=1.8)
    field('C:\\d\\'); k('Return',t=1); field(name+'.ipf'); k('Return',t=3)
    reminder(); return title()

SW={'black':(534,288),'maroon':(554,288),'green':(574,288),'olive':(594,288),'navy':(534,308),'purple':(554,308),'teal':(574,308),'silver':(594,308),
 'palegreen':(534,328),'paleblue':(554,328),'cream':(574,328),'grey2':(594,328),'grey':(534,348),'red':(554,348),'lime':(574,348),'yellow':(594,348),
 'blue':(534,368),'magenta':(554,368),'cyan':(574,368),'white':(594,368)}
COL={'ambient':(237,-26),'diffuse':(263,0),'specular':(288,26),'emissive':(316,52)}
SLIDER={'fitness':(478,192),'shininess':(493,349),'transparency':(397,374)}
def prop(d):
    reminder(); k('ctrl+t',t=2)
    if not win('Selection properties'): raise RuntimeError('no properties dialog')
    for f,v in d.items():
        if f=='name': c(480,119,.3); field(v) if v else k('End','shift+Home','Delete')
        elif f=='type': c(470,156,.3); field(v)
        elif f in COL:
            y,dy=COL[f]; c(592,y,1); x,yy=SW[v]; c(x,yy+dy,.8)
        else:
            x,y=SLIDER[f]; c(x,y,.4)
            if v in ('Home','End'): k(v)
            else: k('Home',t=.2); k(*(['Right']*v),t=.3)
    shot('prop_last',crop='400x440+280+70'); c(383,482,1.8)
BX={'X':193,'Y':276,'Z':360}
def xform(tool,vals,center={},rel=False):
    reminder(); k('alt+t',t=.4); k({'move':'v','rot':'r','scale':'c'}[tool],t=1.8)
    if rel: c(564,75,.5)
    for ax,v in center.items():
        c({'X':747,'Y':835}[ax],75,.3); field(v); k('Tab',t=.6)
    for ax,v in vals.items():
        c(BX[ax],75,.3); field(v); k('Tab',t=.8)
    shot('xf_last',crop='900x130+0+0'); c(564,40,2)
    if win('Reminder'): reminder(); c(564,40,2)
TYPES=['idi','iv','igs','raw','pov','inc','cob','dxf','3ds','stl','obj','nff','rib','txt','bmp','wrl1','wrl2']
def export(t,name):
    reminder(); selall(); k('ctrl+e',t=1.8)
    if not win('Export File'): raise RuntimeError('no export dialog')
    c(545,467,.5); k('Home',t=.2)
    i=TYPES.index(t)
    if i: k(*(['Down']*i),t=.2)
    k('Return',t=.6)
    ext={'wrl1':'_vrml1.wrl','wrl2':'_vrml2.wrl','inc':'.inc'}.get(t,'.'+t)
    c(443,437,.3); field('C:\\d\\x_'+name+ext); k('Return',t=2)
    if win('Warning'): k('y',t=1.5)
    if win('Export File') or win('Warning'): raise RuntimeError('export dialog left open')
    reminder()
def report(name):
    r=subprocess.run(['python3','-B','-I','s/readproj.py',W+'/wineprefix/drive_c/d/%s.ipf'%name],capture_output=True,text=True)
    for l in r.stdout.splitlines(): 
        p=l.split(' ',1)
        print('   ',l[:230])
    if r.stderr: print(r.stderr[-400:])

def aside(name):
    d=W+'/wineprefix/drive_c/d/'
    for f in os.listdir(d):
        if f in (name+'.ipf','.'+name) or f.startswith('x_'+name+'.') or f.startswith('x_'+name+'_vrml'):
            os.rename(d+f,W+'/trash/%d_%s'%(time.time_ns(),f))
def clear():
    for n in ('Warning','Export File','Save As','Selection properties','Insert Simple','Open'):
        if win(n): k('Escape',t=1)
    reminder()

def ensure():
    if title(): return False
    sig(signal.SIGKILL)
    subprocess.run('setsid bash s/start.sh >start.log 2>&1 </dev/null &',shell=True)
    for i in range(40):
        w(3)
        if win('Reminder') or title(): break
    w(6); reminder(); w(2); place(); w(2); reminder()
    return True

def pt(x,y): return (int(round(521+110*x)), int(337.5-110*y))
def extrude(segs=(),nurbs=(),rot=False,tri=None,stage=False):
    reminder(); k('ctrl+g',t=3)
    if reminder(): k('ctrl+g',t=3)
    c(437,76,2); reminder()
    if rot: c(627,76,1.5)
    c(161,76,1.5); reminder()
    if nurbs:
        c(234,76,1)
        for p in nurbs: c(*pt(*p),t=.8)
    for a,b in segs: drag(*pt(*a),*pt(*b),n=5)
    reminder(); shot('ext_lines',crop='900x610+0+0')
    k('Return',t=2); reminder(); k('Return',t=3); reminder()
    if tri:
        shot('ext_prev',crop='900x610+0+0')
    shot('ext_prev',crop='900x610+0+0'); k('Return',t=3); reminder()
    view('i')
def poly(*p): return [(p[i],p[(i+1)%len(p)]) for i in range(len(p))]

def unit(n,look=False):
    reminder(); k('Escape',t=.3); k('ctrl+r',t=2)
    if reminder(): k('ctrl+r',t=2)
    c(430,197,.4); field('C:\\d'); c(585,320,1)
    if look: k('End',t=1); shot('units_end',crop='320x330+290+280')
    k('Home',t=.3)
    if n: k(*(['Down']*n),t=.3)
    k('Return',t=.8); k('Tab',t=.3); c(410,495,2)
    for i in range(3):
        if not win('Preferences'): break
        print('  prefs still open',flush=True); reminder(); c(410,495,2)
    shot('units_set',crop='900x610+0+0')
