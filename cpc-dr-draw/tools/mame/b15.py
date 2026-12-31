import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
disk('b15.dsk', [W+'/runs/b2/files/BARBASE.PIX'])
batch('b15', [ ('from', 'f03', 'barbase', lambda s: fill(s, 3)) ], dsk='b15.dsk')
