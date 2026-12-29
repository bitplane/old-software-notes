from lib import *
B=(1000,1000,3000,2000)
def boxf(off=False,pic=False):
    def f():
        line()
        if off: border()
        tool('fbox')
        if pic: do('i:S,4','w:.8','l:421,161','k:Return','w:1')
        else: fill(1,5)
        put(*B)
    return f
make('BOXF01',boxf()); make('BOXF02',boxf(off=True)); make('BOXF04',boxf(pic=True))
# Edit and Macro menus, for the record
do('m:264,9','w:1'); shot('menuE'); do('c:600,200','w:1'); do('m:140,9','w:1'); shot('menuM'); do('c:600,200','w:1'); do('m:428,9','w:1'); shot('menuX'); do('c:600,200','w:1')
