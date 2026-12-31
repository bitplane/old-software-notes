import sys,importlib
a=sys.argv[2:]; J=importlib.import_module(sys.argv[1]).J
from md import run
if a and a[0]=='from': k=list(J); a=k[k.index(a[1]):]
run(J,a)
