#!/usr/bin/env python3
"""icons.py PREFIX Y X1 X2 ... - click each toolbox icon, take a picture, then join them (half size) into shots/PREFIX.png"""
import sys,os,subprocess,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import a
pre=sys.argv[1]; y=int(sys.argv[2]); files=[]
for i,x in enumerate(sys.argv[3:]):
    n=f'{pre}{i+1:02d}'; a.do(f'c:{x},{y}'); a.do('w:1'); a.do('m:860,640'); a.do('w:.5'); a.do(f's:{n}'); files.append(f'{a.D}/shots/{n}.png')
subprocess.run(['montage','-label','%t']+files+['-tile','3x','-geometry','512x395+3+3',f'{a.D}/shots/{pre}.png'])
