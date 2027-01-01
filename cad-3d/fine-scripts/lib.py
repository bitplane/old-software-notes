import os,shutil
C=D+'/c/CAD3D/'
def sv(n,group=False):
    """saves all (or the chosen ones) as N.3D and pictures the screen"""
    f=C+n+'.3D'
    if os.path.exists(f): print(n,'exists already'); return
    menu('File','SaveGroup' if group else 'SaveAll'); fsel(n+'.3D')
    print(n,'saved' if os.path.exists(f) else 'NOT SAVED',flush=True); shot('m-'+n.lower())
def block(n,x0,y0,x1,y1,seg=None,**k):
    """extruded rectangle, in units"""
    k.setdefault('shade',7); k.setdefault('col',1)
    p=[(round(x*10),round(y*10)) for x,y in ((x0,y1),(x1,y1),(x1,y0),(x0,y0))]
    extrude(n,*p,seg=seg,**k)
def poly(n,*p,**k):
    k.setdefault('shade',7); k.setdefault('col',1)
    extrude(n,*[(round(x*10),round(y*10)) for x,y in p],**k)
def turn(n,*p,**k):
    k.setdefault('shade',7); k.setdefault('col',1)
    spin(n,*[(round(x*10),round(y*10)) for x,y in p],**k)
def ready(n,what,shade=7,col=1): gen(what,n,shade=shade,col=col)
def setseg(n,lo):
    """in an open tool: down to the least (lo), then up; says what the tool shows"""
    for i in range(12): key('Shift_L+Left'); time.sleep(.15)
    time.sleep(1); d=n-lo; tap('Shift_L+Right',d//10); tap('Right',d%10)
def tool(which,n,lo):
    menu('Generate',which); alt('r',1); setseg(n,lo); time.sleep(1.5); shot('seg-'+which.lower()+str(n)); alt('a'); idle()
def op(base,new_name,f,group=False):
    if os.path.exists(C+new_name+'.3D'): print(new_name,'exists already'); return
    load(base+'.3D'); f(); sv(new_name,group)
def reshade(shade,col):
    menu('Objects','Reshade'); shot('reshadebox'); click(188+32*shade,185); click(272 if col==1 else 368,217); key('Return'); time.sleep(1); idle()
def rot(w,d): rotate(w,d)
def sc(w,pc): win(w); scale(pc)
def dr(w,mode,x1,y1,x2,y2):
    win(w); menu('Objects','All'); menu('Objects',mode); drag(x1,y1,x2,y2,'drag')
