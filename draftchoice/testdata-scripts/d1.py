# batch 1: one line and pairs of it
A,B='40,100','160,130'
def base(s): line(s,A,B)
def two(s):
    line(s,'40,60','200,60'); s.layer(2); line(s,'40,140','200,140')
def lay1(s): s.layer(1)
def d(s,name=None,thick=None,space=None,after=True):
    style(s,name,thick,space); base(s)
    if after: style(s,'SOLID','s',3)
def negative(s): line(s,'-50,-20','40,30'); s.keys('ia'); s.still(.4)
def erased(s):
    base(s); line(s,'40,40','160,40'); sel(s,'ee','30,90','170,140'); s.key('y'); time.sleep(.5); s.home()
def moved(s): base(s); sel(s,'em'); s.xy('40,100','60,110'); time.sleep(.5); s.home()
def named(s): base(s); s.layer(1,'WALLS')
def unname(s): s.layer(1,'1-Layer')
def colour(s): base(s); s.layer(1,colour=12)
def lay2(s): s.layer(2); base(s); s.layer(1)
def hidden(s): two(s); s.layer(1); s.layer(2,visible=False); s.layer(1)
def locked(s): two(s); s.layer(1); s.layer(2,protect=True); s.layer(1)
def twol(s): two(s); s.layer(1)
def unhide(s): s.layer(2,visible=True); s.layer(1)
def unlock(s): s.layer(2,protect=False); s.layer(1)
def frac(s): line(s,'40.123456,100.987654','160.5,130.25')
def large(s): line(s,'0,0','1000000,500000')
def small(s): line(s,'40,100','40.001,100.002'); line(s,'40,60','40.5,60')
D=[('L01','line-base',base,None),
 ('L02','line-dashed',lambda s:d(s,'DASHED',None,3),None),
 ('L03','line-dashed-space8',lambda s:d(s,'DASHED',None,8),None),
 ('L04','line-thick',lambda s:d(s,None,'t'),None),
 ('L05','line-fat',lambda s:d(s,None,'f'),None),
 ('L06','line-width-none',lambda s:d(s,None,'n'),None),
 ('L07','line-layer2',lay2,None),
 ('L08','line-layer1-colour12',colour,None),
 ('L09','line-layer1-renamed',named,unname),
 ('L10','two-layers',twol,None),
 ('L11','two-layers-2-hidden',hidden,unhide),
 ('L12','two-layers-2-protected',locked,unlock),
 ('L13','line-moved',moved,None),
 ('L14','line-erased-second',erased,None),
 ('L15','line-negative',negative,None),
 ('L16','line-fraction',frac,None),
 ('L17','line-very-large',large,None),
 ('L18','line-very-short',small,None)]
