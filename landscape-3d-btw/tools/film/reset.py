"""off camera: empty plan at the program's starting size (80 x 100 ft), Trees page showing"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from g import *
home(); click(163, 31, dur=.4); sl(.7); click(205, 50, dur=.4); sl(1.0)
typ('80'); key('Tab'); typ('100'); key('Return'); sl(1.0); key('Return'); sl(1.0); click(147, 246); sl(.5); move(400, 300)
