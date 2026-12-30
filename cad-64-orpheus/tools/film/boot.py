from cad import *
v=Cad(); v.start()
v.tick(200); v.feed('LOAD"CAD 64",8,1\r'); v.tick(1500); v.shot('b1'); v.feed('RUN\r'); v.tick(2500); v.shot('b2'); v.dump('ready'); print(v.pc)
