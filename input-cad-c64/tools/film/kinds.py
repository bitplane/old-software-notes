# with the drawing loaded and on the drawing screen: save it as each of the other six kinds of data
from engine import *
e=Eng(None); e.do('STOP w:.5 STOP w:.5 S w:.5')
for i in range(6): e.do('A w:.5 S w:1'); e.disk(); e.shot('kind%d'%i)
e.close(); print('done')
