import os,sys; W=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,W)
from xd import *
cmds(*sys.argv[2:],shot=f'{W}/../shots/{sys.argv[1]}.png')
