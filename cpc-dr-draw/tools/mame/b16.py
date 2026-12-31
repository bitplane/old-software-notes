import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from draw import *
from disk import disk
disk('b16.dsk', [W+'/runs/b1/files/LBASE.PIX'])
batch('b16', [ ('from', 'port', 'lbase', lambda s: lout(s, 0)) ], dsk='b16.dsk')
