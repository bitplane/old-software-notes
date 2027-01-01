from PIL import Image
import os,time,shutil
os.makedirs(D+'/out/titles',exist_ok=True); os.makedirs(D+'/out/pictures',exist_ok=True); os.makedirs(D+'/out/made',exist_ok=True)
PV=D+'/c/PVDEMO/'
def tcrop(): return grab().crop((200,4,440,20))
def done(n):
    """saves, keeps a copy of the file and of the title bar, and a picture as drawn"""
    graph(); save(); still(.3,2); tcrop().save(D+'/out/titles/'+n+'.png'); grab().crop((0,0,640,480)).save(D+'/out/made/'+n+'.png')
    shutil.copy2(PV+n.upper()+'.PVI',D+'/out/'+n.upper()+'.PVI'); print('made',n,flush=True)
def sh(n,dia=36,length=6,thick=0.5,first=()):
    start(n,dia,length,'cyl',thick=thick,first=first)
def begin(): click(); home()
PAGE={'sdpres':1,'sdtemp':1,'smisc':1,'sbox':1,'swind':2,'swcode':2,'swuser':2,'sscode':2,'hd1':0,'hdlong':0,'ttl1':0,'ttlbig':0,'highchr':0}
def same_title(n):
    ref=Image.open(D+'/out/titles/'+n+'.png').convert('RGB').tobytes(); return tcrop().convert('RGB').tobytes()==ref
def reopen(n):
    menu('File',1); still(.3); filename(n); k('Return'); time.sleep(.5)
    if px(300,140)==TEAL: c(374,241); time.sleep(.5)
    still(.4,4); opened(n); home(); at(380,430); time.sleep(.3); still(.4,6)
    if not same_title(n): shot('bad-'+n); print('WRONG TITLE',n,flush=True); return
    os.makedirs(D+'/out/pictures',exist_ok=True)
    if n in PAGE:
        menu('Input',PAGE[n]); still(.4,4); grab().crop((0,0,640,480)).save(D+'/out/pictures/'+n+'.png'); menu('Input',3); still(.4,4)
    else: grab().crop((0,0,640,480)).save(D+'/out/pictures/'+n+'.png')
    p=PV+n.upper()+'.PCX'
    if os.path.exists(p): os.remove(p)
    menu('Output',3); time.sleep(.4); c(237,239)
    for _ in range(40):
        time.sleep(.2)
        if os.path.exists(p) and os.path.getsize(p)>1000: break
    still(.4,3); k('Return'); time.sleep(.4); home()
    if os.path.exists(p): shutil.copy2(p,D+'/out/'+n.upper()+'.PCX'); print('opened',n,flush=True)
    else: shot('bad-'+n); print('NO PCX',n,flush=True)
