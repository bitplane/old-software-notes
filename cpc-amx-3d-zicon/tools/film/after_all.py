"""the film's steps, then the files read back, and ROOF opened again after a restart and its screen saved"""
import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import *
print(open(sys.argv[1]).read())
here = os.path.dirname(os.path.abspath(__file__))
BOOT = ['N run"zicon', 'K Return', 'W 25', 'K Space', 'W 30', 'IDLE']
EXIT = menu('disk', 5, 1.5) + ['B m 10', 'W 6']
s = ['SP 1', 'P 200 200', 'IDLE'] + EXIT + ['S z_reset']
s += subprocess.run([sys.executable, here + '/after.py', 'barn', 'door', 'yard', 'silo', 'roof'], capture_output=True, text=True).stdout.splitlines()
s += ['N call 0', 'K Return', 'W 4'] + BOOT + menu('disk', 0) + ans('roof', 1) + ['IDLE', 'P 330 30', 'S z_roof'] 
for nm in ['barn','door','yard','silo']: s += clear() + menu('disk', 0) + ['W .8', 'FLUSH', 'W .33', 'FLUSH'] + ans(nm, 1) + ['IDLE', 'P 330 30', 'S z_' + nm]
s += clear() + menu('disk', 0) + ans('roof', 1) + ['IDLE', 'P 330 30']
s += menu('output', 0) + ans('roof', 1) + ['IDLE', 'S z_scr'] + EXIT + ['N memory &3fff:load"roof.zsc",&4000', 'K Return', 'W 12', 'DUMP dzsc', 'S z_zsc']
print('\n'.join(s))
