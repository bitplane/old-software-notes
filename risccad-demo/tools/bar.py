#!/usr/bin/env python3
"""bar.py OUT name:X,Y ... - click each icon and keep only the help bar's prompt; join them into shots/OUT.png"""
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import a
files=[]
for s in sys.argv[2:]:
    n,xy=s.split(':'); a.do('c:'+xy); a.do('w:.7'); a.do(f's:b_{n},16,675,515,22')
    f=f'{a.D}/shots/b_{n}.png'; files+=['-label',n,f]
subprocess.run(['montage']+files+['-tile','2x','-geometry','+4+1',f'{a.D}/shots/{sys.argv[1]}.png'])
