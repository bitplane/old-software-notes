#!/usr/bin/env python3
"""dr.py STEP... - drive RiscCAD 8.01 at 1280x1024 with the toolboxes laid out down the right side. Steps of b.py, plus:
NEW            throw the drawing away and start a blank one;  NEW:c  the drawing has no unsaved changes
T:line1 ...    choose a tool: line1-11 circle1-9 arc1-8 point1-7 text1-6 dim1-23 con1-6 sym sel enq edit; TM: the same with Menu
P:X,Y          click Select at X,Y mm;  PA: Adjust;  PN: Menu;  PC: Ctrl+Select (reference point);  PH: hold;  MP: move there only
SAVE:name      save as $.D.name with the disc button and list what the reader finds;  SEL  select all"""
import os,sys,time,subprocess
import b
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.dirname(HERE)
S=float(os.environ.get('S','5')); X0=float(os.environ.get('X0','50')); Y0=float(os.environ.get('Y0','1595'))
def px(a): x,y=[float(q) for q in a.split(',')]; return f'{X0+S*x:.0f},{Y0-S*y:.0f}'
BOX=dict(line=(1081,[152,183],6),circle=(1081,[252,283],5),arc=(1081,[354,384],5),point=(1081,[463],7),text=(1091,[555],6),dim=(1001,[654,685,715,745],6),con=(1091,[881],6))
ONE=dict(sym=(24,273),sel=(24,395),enq=(24,335),edit=(24,365))
def tool(n):
    if n in ONE: return '%d,%d'%ONE[n]
    k=n.rstrip('0123456789'); i=int(n[len(k):])-1; x,ys,c=BOX[k]; return f'{x+30*(i%c)},{ys[i//c]}'
def do(c):
    k,_,a=c.partition(':')
    if k=='NEW':
        for q in ('c:75,100','w:1')+(() if a else ('c:663,631','w:1'))+('c:1157,1014','w:2','c:700,940','w:.3'): b.do(q)
    elif k=='T': b.do('c:'+tool(a))
    elif k=='TM': b.do('n:'+tool(a)); time.sleep(.6)
    elif k in ('P','PA','PN','MP'): b.do({'P':'c:','PA':'a:','PN':'n:','MP':'m:'}[k]+px(a)); time.sleep(.15)
    elif k=='PC':
        for q in ('m:'+px(a),'H:Control_L','c:'+px(a),'R:Control_L'): b.do(q)
    elif k=='PH': b.do('p:'+px(a))
    elif k=='OPEN':
        for q in ('k:F12','w:.5','t:filer_run <D>.'+a.replace('.','p'),'k:Return','w:.3','k:Return','w:2.2','c:700,940','w:.4'): b.do(q)
    elif c=='CLOSE': b.do('c:75,100'); time.sleep(.8)
    elif k=='DRIVER':   # DRIVER:Folder.Name - open its folder and drop it on the Plot box
        f,n=a.split('.'); at=dict(DraftPro=(76,787),DraftProT=(170,787),DXY1300=(264,787),DXY1300T=(76,849),CSV=(76,787),DXF=(170,787),DXF_E=(264,787),Lister=(76,849),MP3x00=(76,787))[n]
        for q in ('a:97,70','w:1','k:F12','w:.5',f't:filer_opendir HostFS::HostFS.$.Work.!Drivers.Drivers.{f} 60 560 600 250','k:Return','w:.4','k:Return','w:1.5',f'g:{at[0]},{at[1]},220,250','w:1.2','s:drv-'+n,'k:Return','w:.5','c:598,592','w:.4','c:58,754','w:.4'): b.do(q)
    elif k=='PLOT':
        for q in ('c:700,940','a:97,70','w:1','c:484,520','w:.4','c:679,520','w:.8','u:<D>.'+a,'k:Return','w:.8','c:670,592','w:3','s:plotted','c:760,608','w:.5'): b.do(q)
        g=[x for x in os.listdir(W+'/rpc4/hostfs/D') if x.split(',')[0]==a]; print('PLOT',a,g or 'FAILED',flush=True)
        if not g: b.do('s:fail-'+a); b.do('k:Return'); b.do('k:Escape')
    elif k=='MENU':     # MENU:mainY,itemY[,1]  menu opened at 300,700; with ,1 go on into the item's own box
        v=a.split(',')
        for q in ('n:300,700','w:.5',f'm:340,{v[0]}',f'm:370,{v[0]}',f'm:400,{v[0]}','w:.3',f'm:400,{v[1]}'): b.do(q)
        for q in ((f'm:480,{v[1]}',f'm:530,{v[1]}',f'm:560,{v[1]}','w:.6') if len(v)>2 else (f'c:400,{v[1]}','w:.5')): b.do(q)
    elif k=='XY':
        x,y=a.split(',')
        for q in ('n:24,754','w:.4','u:'+x,'k:Down','u:'+y,'k:Return','w:.4','c:700,940','w:.2'): b.do(q)
    elif c=='SEL':
        for q in ('T:line1','T:sel','m:500,900','w:.3','k:Control_L+a','w:.8'): do(q)
    elif k=='SAVE':
        a=a.replace('.','p')
        f=f'{W}/rpc4/hostfs/D/{a},020'; t0=time.time()
        for q in ('m:500,900','c:33,70','w:1.2','u:<D>.'+a,'k:Return','w:1.5'): b.do(q)
        if os.path.exists(f) and os.path.getmtime(f)<t0-1: b.do('k:Return'); time.sleep(1.5)
        if os.path.exists(f) and os.path.getmtime(f)>t0-2: subprocess.run(['python3','-I',HERE+'/riscad.py',f])
        else: print('SAVE FAILED',a); b.do('s:fail-'+a); b.do('k:Return'); b.do('k:Escape')
        sys.stdout.flush()
    else: b.do(c)
if __name__=='__main__':
    for c in sys.argv[1:]: do(c)
