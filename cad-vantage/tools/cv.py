# cv.py - works CAD Vantage on the hidden display :241 with the mouse and keyboard (run on EMU_HOST)
import subprocess,time,os
D=os.path.expanduser('~/tmp/cad-vantage-learn'); ENV=dict(os.environ,DISPLAY=':241'); SLOW=float(os.environ.get('SLOW','1'))
AREA=(330,470)  # a free place in the drawing area for the pointer
def x(*a): subprocess.run(['xdotool',*map(str,a)],env=ENV,check=True)
def nap(s): time.sleep(s*SLOW)
def key(*k):
    for i in k: x('key',i); nap(.12)
def typ(s): x('type','--delay','25','--',s); nap(.08)
def click(p,b=1): x('mousemove',*p); nap(.08); x('click',b); nap(.15)
def shot(n,crop='768x576+0+0'): subprocess.run(['import','-display',':241','-window','root','-crop',crop,'+repage','+dither','-colors','200',f'PNG8:{D}/shots/{n}.png'])
def sel(s): key('Home','shift+End'); typ(str(s))      # replaces what is in a field
def at(px,py):                                          # a position typed in the Coordinate Input box
    click(AREA,3); nap(.35); sel(px); key('Tab'); sel(py); key('Return'); nap(.25)
def end(): click(AREA,3); nap(.35); key('Tab','Tab','Tab','Tab','Return'); nap(.25)
def cmd(k): key('ctrl+'+k); nap(.2)
OPT=dict(linecolor=61,linetype=78,linewidth=95,ttonly=121,font=138,angle=155,orient=172,just=189,pointcolor=215,pointtype=232,pointsize=249,selcolor=275,plotscale=292,cursor=309,snap=326,coords=343)
def opt(n): click((166,41)); nap(.2); click((230,OPT[n])); nap(.45)
def val(n,v): opt(n); sel(v); key('Return'); nap(.2)
RAD=dict(linetype=[(128,y) for y in (156,198,240,290,340)],pointtype=[(186,y) for y in (197,226,254,282)],snap=[(94,y) for y in (177,209,242,274)],
 h=[(134,y) for y in (156,191,227)],v=[(139,y) for y in (289,326,362)])
OKB=dict(linetype=(162,382),pointtype=(227,332),snap=(87,341),just=(337,171),color=(101,371))
def radio(n,i): opt(n); click(RAD[n][i]); click(OKB[n]); nap(.2)
def just(h,v): opt('just'); click(RAD['h'][h]); click(RAD['v'][v]); click(OKB['just']); nap(.2)
def color(which,col,row):
    opt(which); click((73+26*col,118+int(23.2*row))); click(OKB['color']); nap(.2)
    if (col,row)==(7,5): nap(.4); key('Return'); nap(.2)   # white: 'Use it anyway?' Yes
def font(name,style='Regular',size=24,under=0,strike=0,col=0,then=1):  # col: how far down the colour list
    opt('font'); typ(name); key('Tab'); typ(style); key('Tab'); typ(str(size))
    if strike: key('alt+k')
    if under: key('alt+u')
    if col is not None: key('alt+c','Home'); [key('Down') for _ in range(col)]
    if then: key('Return'); nap(.3)
def dump(n): subprocess.run(['python3','-I',D+'/tools/cvdump.py',f'{D}/box/pfx9/drive_c/d/{n}'])
def fresh():
    new(); key('n'); nap(.4)
def menu(m,y): click(dict(file=(18,41),edit=(50,41),draw=(85,41),view=(122,41),help=(209,41))[m]); nap(.2); click((dict(file=60,edit=90,draw=120,view=160,help=250)[m],y)); nap(.4)
def line(*p): cmd('l'); [at(*q) for q in p]
def arc(a,c,b): cmd('a'); at(*a); at(*c); at(*b)
def circle(c,p): cmd('i'); at(*c); at(*p)
def pt(*p): cmd('p'); [at(*q) for q in p]
def text(p,s): cmd('t'); at(*p); nap(.3); typ(s); key('Return'); nap(.3)
def saveas(n):
    menu('file',112); nap(1); sel('C:\\D\\'+n); key('Return'); nap(.8)
    f=f'{D}/box/pfx9/drive_c/d/{n}'
    if not(os.path.exists(f) and time.time()-os.path.getmtime(f)<20): shot('failed','1024x768+0+0'); raise SystemExit('NOT SAVED: '+n)
def new(): menu('file',61); nap(.5)

# --- a record of what was asked for, to check the files against ---
import json,math
ST=dict(ltype=0,lwidth=0,lcol=0,font='Arial',style='Regular',size=24,under=0,strike=0,tcol=0,tangle=0,torient=0,h=0,v=0,ptype=0,pcol=0,psize=2); REC=[]
LT=['solid','dash','dot','dash-dot','dash-dot-dot']; PT=['plus','x','circle','box']; HN=['left','center','right']; VN=['top','baseline','bottom']
def setl(t=None,w=None,c=None):
    if t is not None and t!=ST['ltype']: radio('linetype',t); ST['ltype']=t
    if w is not None and w!=ST['lwidth']: val('linewidth',w); ST['lwidth']=w
    if c is not None and c!=ST['lcol']: color('linecolor',*c); ST['lcol']=c
def setp(t=None,s=None,c=None):
    if t is not None and t!=ST['ptype']: radio('pointtype',t); ST['ptype']=t
    if s is not None and s!=ST['psize']: val('pointsize',s); ST['psize']=s
    if c is not None and c!=ST['pcol']: color('pointcolor',*c); ST['pcol']=c
def sett(angle=None,h=None,v=None,orient=None,**f):
    if f:
        n={**{k:ST[k] for k in('font','style','size','under','strike','tcol')},**f}
        font(n['font'],n['style'],n['size'],n['under']!=ST['under'],n['strike']!=ST['strike'],n['tcol']); ST.update(n)
    if angle is not None and angle!=ST['tangle']: val('angle',angle); ST['tangle']=angle
    if orient is not None and orient!=ST['torient']: val('orient',orient); ST['torient']=orient
    if h is not None and (h,v)!=(ST['h'],ST['v']): just(h,v); ST.update(h=h,v=v)
def L(*p):
    line(*p)
    for a,b in zip(p,p[1:]): REC.append(['line',a,b,LT[ST['ltype']],ST['lwidth'],ST['lcol']])
def A(a,c,b): arc(a,c,b); REC.append(['arc',a,c,b,LT[ST['ltype']],ST['lwidth'],ST['lcol']])
def C(c,p): circle(c,p); REC.append(['circle',c,p,LT[ST['ltype']],ST['lwidth'],ST['lcol']])
def P(*q):
    pt(*q)
    for a in q: REC.append(['point',a,PT[ST['ptype']],ST['psize'],ST['pcol']])
def text(p,s): cmd('t'); at(*p); nap(.3); sel(s); key('Return'); nap(.3)
def T(p,s): text(p,s); REC.append(['text',p,s,*[ST[k] for k in('font','style','size','under','strike','tcol','tangle','torient')],HN[ST['h']],VN[ST['v']]])
def done(n,note=''):
    menu('view',161); nap(.6); saveas(n+'.DWG'); json.dump(dict(note=note,rec=REC),open(f'{D}/box/pfx9/drive_c/d/{n}.json','w')); REC.clear(); shot('d-'+n); dump(n+'.DWG')
def pick(a,b): cmd('e'); at(*a); at(*b)
def edit(n): click((50,41)); nap(.2); click((90,dict(undo=61,select=87,cut=104,copy=121,paste=138,delete=155,rotate=172,scale=189,change=206,list=223,clear=240)[n])); nap(.4)
def openf(n): menu('file',78); nap(1); sel('C:\\D\\'+n); key('Return'); nap(1)
def alive(): 
    r=subprocess.run(['xwininfo','-root','-tree'],env=ENV,capture_output=True,text=True).stdout; return 'Debugger' not in r and 'CAD Vantage' in r
def wait_win(name,secs=8):                              # until a window with this title shows
    for _ in range(int(secs*5)):
        if subprocess.run(['xdotool','search','--onlyvisible','--name',name],env=ENV,capture_output=True,text=True).stdout.split(): nap(.3); return
        time.sleep(.2)
    shot('failed','1024x768+0+0'); raise SystemExit('no window '+name)
def saveas(n):                                          # by keys: with the mouse, Wine now and then never showed the box and hung
    x('mousemove',560,560); key('alt+f'); nap(.3); key('a'); wait_win('^Save As$'); sel('C:\\D\\'+n); key('Return'); nap(.8)
    f=f'{D}/box/pfx9/drive_c/d/{n}'
    if os.path.exists(f) and time.time()-os.path.getmtime(f)>20: key('y'); nap(.8)      # replace it?
    if not(os.path.exists(f) and time.time()-os.path.getmtime(f)<20): shot('failed','1024x768+0+0'); raise SystemExit('NOT SAVED: '+n)
def openf(n): x('mousemove',560,560); key('alt+f'); nap(.3); key('o'); wait_win('^Open File$'); sel('C:\\D\\'+n); key('Return'); nap(1)
def px(x0,y0): return (round(5+x0*4.84),round(532-y0*4.83))   # screen place of a drawing position in the first view, 0,0 to 133.9,100
CHG=dict(linecolor=(72,157),linetype=(72,189),linewidth=(72,221),font=(72,252),angle=(72,286),orient=(242,157),just=(242,189),pointcolor=(242,221),pointtype=(242,252),pointsize=(242,286))
def change(n): edit('change'); nap(.3); click(CHG[n]); click((174,339)); nap(.5)
