# the same for 3.6.4: tools by their icons, its own Export window
import sys,os,time
sys.dont_write_bytecode=True
import ui
A,C,E,S_,DD,T=('c 848 113','c 919 113','c 943 113','c 848 160','c 943 137','c 967 137')
def dr(icon,*pts,ends=1): return [icon,'s .4']+['xy '+p for p in pts]+['end']*ends
S={'v5-arc-across-0':dr(A,'100 100 140 70 140 130'),
   'v5-ellipse':dr(E,'150 100 210 100 150 130'),
   'v5-spline':[S_,'s 1.5','dc 60 717','s .5','xy 20 80 50 120 80 60 110 100','end','end'],
   'v5-dim-diagonal':dr(DD,'20 20','80 65','40 60',ends=2),
   'v5-text':[T,'s .8','c 809 395','s .3','c 600 438','s .3','dc 500 358','t HOLE','k Return','s .6','xy 50 50','s .3','dc 460 717','t 0','k Return','s .3','end','s .3']}
S['v5-line-thin']=dr('c 968 113','20 20 80 20',ends=2)
for n in sys.argv[1:]:
    for c in ['new','abs','none','lt 1']+S[n]: ui.do(c)
    ui.do('save '+n)
    for c in ['clear','k alt+f x','s 1','c 287 217','s .3','c 432 595','s 1','t C:\\n\\%s.dxf'%n,'k Return','s 1.5']: ui.do(c)
    ui.yes()
    print(n,os.path.exists(f'{ui.D}/prefix/drive_c/n/{n}.cad'),os.path.exists(f'{ui.D}/prefix/drive_c/n/{n}.dxf'),flush=True)
    ui.do('shot m-%s 810x590+0+95'%n)
