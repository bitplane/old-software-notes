#!/usr/bin/env python3
"""orbit.py FROM SWEEP [STEP] [WAIT] - drag in a circle round the middle of the view (628,413), so that the part turns by SWEEP degrees about the picked edge"""
import sys,subprocess
from math import *
a,s=float(sys.argv[1]),float(sys.argv[2]); st=float(sys.argv[3]) if len(sys.argv)>3 else .6; w=sys.argv[4] if len(sys.argv)>4 else '.05'
R=230; P=lambda q:[str(round(628+R*1.45*cos(radians(q)))),str(round(413+R*sin(radians(q))))]
n=round(abs(s)/st); c=['xdotool','mousemove',*P(a),'sleep','.3','mousedown','1','sleep','.3']
E=lambda q:q
# points on an ellipse whose true angle round the middle runs evenly
def pt(q): t=atan2(sin(radians(q))/R,cos(radians(q))/(R*1.45)); return P(degrees(t))
c[2:4]=pt(a)
for i in range(1,n+1): c+=['mousemove',*pt(a+s*i/n),'sleep',w]
subprocess.run(c+['sleep','.6','mouseup','1','sleep','.3'],env=dict(__import__('os').environ,DISPLAY=':601'))
