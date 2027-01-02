# reopen.py NAME...: each in a freshly started program: Load, picture, prompt showing the drawing's name
import sys,os
sys.path.insert(0,'s');from lib import *
dwg=os.environ.get('DWG')=='1'
a=[]
for n in sys.argv[1:]:
    a+=['menu:119','menu:55','s:1','kc:'+n.lower(),'k:Return','s:1','k:Return','s:5','k:71','s:2','k:73','s:3','shot:R_'+n]
    a+=['menu:135','s:1','shot:P_'+n,'k:Escape','s:1']
    if dwg: a+=['menu:151','s:1.5','kc:'+n.lower(),'k:Return','s:15']
    a+=restart
run(a)
