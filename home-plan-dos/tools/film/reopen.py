# a fresh program (run fresh.sh first): load the saved plan and take its picture
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from take import *
g.key('Shift_L',.1); SC['n1'](); SC['n2'](); SC['s3'](); g.shot('reload_full'); g.key('Alt_L+h'); s(1); g.sync(); mv(600,440); g.key('F5',.1); s(1); g.shot('reload')
