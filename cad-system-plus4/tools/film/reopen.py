"""After the film, on a fresh start: load "picnic" from the disk, draw it (shots/reopened.png); then type the old table (feet under the top) and save it as picnic-old."""
from cad import *
def start():
    b=Cad.start(); b.wait(3); b.until('kilepes',90); b.wait(1); return b
def stand(b,v):
    b.item(1); b.until('nezo',30); b.wait(.5)
    for n in v: b.type(str(n)+'\n',.1); b.wait(.3)
    b.key('SPACE',.8); b.until('kilepes',30); b.wait(.5)
def draw(b,f):
    b.item(4,.1); t=0
    while not b.gfx() and t<90: b.wait(.5); t+=.5
    b.wait(12); b.png(f); b.key('SPACE',.5); b.until('kilepes',30); b.wait(.5)
def store(b,mode,name):
    b.item(5); b.until('targy',30); b.wait(.8); b.type(mode,.5); b.until('nev',30); b.wait(.5); b.type(name+'\n',.2); b.wait(8); b.key('SPACE',.5); b.until('kilepes',30); b.wait(.5)
b=start(); store(b,'1','picnic'); stand(b,[170,-140,110,36,29,15]); draw(b,'reopened')
b.item(6); b.until('ready',30); b.wait(.5)
src=open('film.py').read()
for l in ['8020 data 0,14,29,72,14,29,72,44,29,0,44,29','8021 data 0,0,17,72,0,17,72,10,17,0,10,17','8022 data 0,48,17,72,48,17,72,58,17,0,58,17',
    '8023 data 12,20,0,12,20,29,12,38,29,12,38,0','8024 data 12,0,17,12,58,17','8025 data 60,20,0,60,20,29,60,38,29,60,38,0','8026 data 60,0,17,60,58,17',
    '8027 data 0,24,29,72,24,29,0,34,29,72,34,29','8028 data 999','9020 data 1,2,3,4,1,0,5,6,7,8,5,0','9021 data 9,10,11,12,9,0','9022 data 13,14,15,16,0,17,18,0',
    '9023 data 19,20,21,22,0,23,24,0','9024 data 25,26,0,27,28,0','9025 data 999']:
    b.type(l+'\n',.06); b.wait(.3)
b.type('run\n',.2); b.until('kilepes',60); b.wait(.5); b.item(2); b.until('kilepes',30); b.wait(1); b.item(3); b.until('kilepes',30); b.wait(1)
store(b,'2','picnic-old'); store(b,'1','picnic'); store(b,'1','picnic-old')
stand(b,[3000,28.9,15,36,29,15]); draw(b,'old-end'); print('done')
