# data2.py - the place of the door's lower outer corner (marker 1 of part 1) against time, exported from the plot window for both tries
from win import *
for n in ("GARAGE1","GARAGE2"):
    fresh(); wide(); open_(n); zoom(); fm("Simulation/Plot/2","w:1.5","dn:617,365","w:.4","mv:625,374","mv:627,383","w:.2","up:627,383","w:1","772,207","w:.3","772,221","w:.3","cc:772,234","w:.5","shot:x1_"+n,"527,588","w:1","shot:x2_"+n)
    fm("dn:617,365","w:.4","mv:625,374","mv:627,401","w:.3","up:627,401","w:1.2","shot:x3_"+n); print(fm("dlg"),flush=True)
    fm("t:c:\\work\\%s.txt"%n,"w:.3","shot:x4_"+n,"k:Return","w:1.5","shot:x5_"+n); print(fm("dlg"),flush=True)
