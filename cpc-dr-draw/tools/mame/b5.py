import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
R=W+'/runs/'
disk('b5.dsk',[R+'b2/files/BARBASE.PIX',R+'b3/files/CFILL.PIX',R+'b3b/files/LTWO.PIX',R+'b1/files/LBASE.PIX'])
def zin(s):
    chng(s, 'view'); s.m2(0, q=5); s.at(1.0, 9.0); s.at(3.0, 7.5); s.done(20)
def pan(s):
    chng(s, 'view'); s.m2(3, q=5); s.at(5.0, 7.0, q=20)
def wide(s):
    view(s, 2); add(s, 'line')
    s.pick(74, 66, 3); s.pick(692, 228, 3); s.done(8)
def two(s):
    bar(s, (1,7), (4,9)); bar(s, (3,8), (6,10)); colr(s, 2)
def back(s):
    sel(s, (2.75,7.75), (6.25,10.25)); view(s, 4)
def selcol(s):
    sel(s, (0.75,6.5), (4.5,9.5)); colr(s, 2)
batch('b5', [
 ('from', 'baruni', 'barbase', lambda s: scal(s, (1.0,6.0), (7.0,10.0), uni=0)),
 ('from', 'barnon', 'barbase', lambda s: scal(s, (1.0,7.5), (7.0,8.5), uni=1)),
 ('from', 'cellipse', 'cfill', lambda s: scal(s, (1.0,7.25), (7.0,8.75), uni=1)),
 ('new', 'bars2', two),
 ('from', 'barsback', 'bars2', back),
 ('from', 'selred', 'ltwo', selcol),
], dsk='b5.dsk')
batch('b5b', [
 ('from', 'gridoff', 'lbase', lambda s: grid(s, 0)),
 ('from', 'gridx2', 'lbase', lambda s: grid(s, 1)),
 ('from', 'gridhalf', 'lbase', lambda s: grid(s, 2)),
 ('from', 'snapoff', 'lbase', lambda s: grid(s, 3)),
 ('from', 'land', 'lbase', lambda s: lout(s, 1)),
 ('from', 'full', 'lbase', lambda s: lout(s, 2)),
 ('from', 'zoomin', 'lbase', zin),
 ('from', 'zoomout', 'lbase', lambda s: view(s, 2)),
 ('from', 'pan', 'lbase', pan),
 ('from', 'lwide', 'lbase', wide),
], dsk='b5.dsk')
