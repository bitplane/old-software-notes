import sys,os; sys.path.insert(0,os.path.expanduser('~/work/megacad/fine')); from mc import *
def done(n): home(); saveas(n+'.PRT'); shot(n); print(n,flush=True)
UNIT=dict(cal=292,mm=312,stopa=332,m=392)
def siatka(): home(); men('sia'); waitbox(); nap(.6)
def closes(): click(387,245); nap(.5); home()
def unit(u): siatka(); click(368,UNIT[u]); nap(.4); shot('unit_'+u); closes()
def grid(vals):
    siatka()
    for p,v in vals: click(*p); sel(v); nap(.2)
    shot('grid'); closes()
def flag():                                          # an own symbol: a pole and a flag, handle at the foot
    home(); men('mak','new'); nap(.6)
    if boxopen(): shot('q'); click(511,418); nap(.4)
    home(); line((50,50),(50,70),(60,65),(50,60))
    home(); men('mak','rpnt'); nap(.5); kb(); xy(50,50); key('Escape'); home()
    dbinfo('NAZWA:Flag','TYP:20x10'); home(); savemac('FLAG.MAC'); shot('flagmac')
def job(n):
    if n=='flag': flag(); return
    if n=='nest':
        home(); men('mak','new'); nap(.6)
        if boxopen(): click(511,418); nap(.4)
        home(); insmac('FLAG.MAC',[(50,50,0,1),(70,50,0,1)])
        men('mak','rpnt'); nap(.5); kb(); xy(50,50); key('Escape'); home(); dbinfo('NAZWA:Pair','TYP:2'); home(); savemac('PAIR.MAC'); shot('pairmac'); return
    new(); attr('#','#','#','#','#')
    if n=='line-recoloured':
        line((20,20),(80,50)); click(1010,53); nap(1); click(858,197); nap(.3); shot('ea'); click(753,294); nap(.8); click(*px(50,35)); nap(.6); rclick(500,300); nap(.8); shot('ea2')
    elif n=='line-colour12': attr(C=12); line((20,20),(80,50))
    elif n=='units-inch': unit('cal'); line((0,0),(4,2)); done(n); unit('mm'); return
    elif n=='units-foot': unit('stopa'); line((0,0),(1,0.5)); done(n); unit('mm'); return
    elif n=='units-metre': unit('m'); line((0,0),(0.1,0.05)); done(n); unit('mm'); return
    elif n=='grid-origin':
        grid([((358,103),7),((358,125),13),((358,195),12.5),((358,217),12.5),((516,103),3),((516,125),4),((516,195),2.5),((516,217),2.5)])
        line((20,20),(80,50)); done(n)
        grid([((358,103),0),((358,125),0),((358,195),20),((358,217),20),((516,103),0),((516,125),0),((516,195),5),((516,217),5)]); return
    elif n=='many-objects':
        tool(R[0]); kb(); [xy(20+i,20 if i%2==0 else 40) for i in range(201)]; key('Escape'); home()
        tool(R[8]); click(840,742); nap(.3); sel(3); key('Return'); nap(.5); kb(); [xy(30+20*i,55+12*j) for j in range(8) for i in range(10)]; key('Escape'); home()
    elif n=='symbol-placed': insmac('FLAG.MAC',[(40,40,0,1)])
    elif n=='symbol-turned-30-scale-2': insmac('FLAG.MAC',[(40,40,30,2)])
    elif n=='symbol-mirrored':
        insmac('FLAG.MAC',[(40,40,0,1)]); edit(R[8]); click(*L[1]); nap(.8); shot('msel'); rclick(500,300); nap(.6); shot('msel2'); kb(); xy(100,0); xy(100,100); copies(0)
    elif n=='symbol-nested': insmac('PAIR.MAC',[(60,40,0,1)])
    done(n)
ready()
for n in sys.argv[1:]: job(n)
