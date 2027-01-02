import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
"""The scripts new.py, mk.py and reopen.py need ed.py, make.py and a.py from ../../notes/tools beside them."""
from ed import *
import ed
Q=((-120,-40,30),(-90,85,30),(65,110,30),(140,-25,30))
def sh(n): go('m:700,680','w:.5',f's:{n},0,20,700,560')
import make
make.plane_=ed.plane
from make import newobject,flag,lamp,put,edit,pick,sel,pt,snapgrid,extrude,sweep,matrix,pair,allsel,key,P1,P2
