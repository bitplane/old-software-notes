# once per boot: grid hidden, data snap off
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dl import *
gridtoggle(); datasnap(False); nap(.5); shot("init")
