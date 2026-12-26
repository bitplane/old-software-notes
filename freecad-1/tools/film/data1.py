# data1.py - opens the film's three drawings again, each after a fresh start, and takes the reference pictures; then looks at the plot window's menu
from win import *
for n,p in (("GARAGE0",()),("GARAGE1",(1,54,93,106)),("GARAGE2",(1,99,181))):
    fresh(); wide(); open_(n); print(n,"opened",fm("dlg"),flush=True); zoom()
    if not p: fm("mv:1300,740","w:.3"); shot("ref_"+n)
    for k in p: anim(); frame(k); fm("1394,588","w:.6","180,16","w:.3","mv:1300,740","w:.3"); shot("ref_%s-%d"%(n,k))
fm("Simulation/Plot/2","w:1.5","dn:617,365","w:.6"); shot("p0"); fm("mv:625,374","w:.3","mv:627,401","w:.5"); shot("p1"); fm("mv:900,700","up:900,700","w:.5"); shot("p2")
