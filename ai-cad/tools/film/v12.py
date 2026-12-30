from rec import *
a=[]
def s(): a.append(grab()); sheet('v12', a, 3)
click(1.5, 0.08); wait(0.5); s()
press(*M(5), 2.0); s()
press(*F(6), 2.0); s()
enter(2.5); s()
