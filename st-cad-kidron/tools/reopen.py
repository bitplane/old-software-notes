"""reopen.py NAME - opens a drawing in a fresh start, takes the screen as l-NAME, saves it again as R plus the name and compares: only an empty record at the end may have been added"""
import sys
from st import *
n=sys.argv[1]; C=D+'/c/STCAD/'; r=('R'+n)[:8]
start(); move(639,399); load(n); time.sleep(.5); shot('l-'+n); cmd('save',.6); cmd(r,1.5)
if not os.path.exists(C+r+'.CAD'): sys.exit(n+' NOT SAVED AGAIN')
a=open(C+n+'.CAD','rb').read(); b=open(C+r+'.CAD','rb').read(); print(n,len(a),'same, one empty record more' if b==a+b'\0\r\n0\r\n0\r\n\r\n0\r\n0\r\n' else 'DIFFERENT',flush=True)
