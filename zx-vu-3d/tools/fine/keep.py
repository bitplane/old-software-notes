"""Picture > Keep: a SCREEN$ of the cube. python3 -B keep.py keephid keepshade keepink"""
import sys
from lib import *
from draw import box
xvfb()
try:
    for name in sys.argv[1:]:
        note('==',name); fresh(); create(); box(); quit_create(); display(); turn(4,4); dtap('m',4)
        press('p',after=2)
        if name=='keephid': press('h',after=3); wait_still(5,200)
        if name=='keepshade': press('s',after=2); waitfor('source'); press('a',after=1.5); press('l',after=3); wait_still(5,200)
        if name=='keepink':
            press('c',after=2)
            for a in '12062'[:5]:
                print(screen().split('\n')[:3]); press(a,0.15,1.5)
            wait_still(2,30)
        picture(name+'-before')
        press('k',after=2); print(screen()[:400])
        for ch in name: press(ch,0.12,0.25)
        press('Return',after=1.5); waitfor('press any key'); press('a',after=4); wait_still(3,60)
        fdialog('F6',name+'.tzx'); os.rename(W+'/'+name+'.tzx',W+'/out/'+name+'.tzx')
        note('  SAVED',name,os.path.getsize(W+'/out/'+name+'.tzx'))
finally: end()
