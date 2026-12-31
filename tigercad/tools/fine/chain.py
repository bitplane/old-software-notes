import sys, importlib
from drv import run
for n in sys.argv[1:]: run(importlib.import_module(n).J)
print('END')
