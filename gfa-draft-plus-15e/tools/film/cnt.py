from hand import *
h=Hand(); import time
a=h.frame(); t=time.time(); time.sleep(8); b=h.frame(); print(a,b,(b-a)/(time.time()-t),h.pos()); h.shot('now')
