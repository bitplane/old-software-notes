from rec import *
t=time.time(); a=[grab()]; print(find()); sheet('b4', a, 2)
key('Return',1.0); a.append(grab()); sheet('b4', a, 2); print(cpu(), time.time()-t)
key('KP_6',1.0); a.append(grab()); sheet('b4', a, 2); print(cpu(), time.time()-t)
