"""mk.py recipes.py name...   make drawings"""
import sys, traceback; from lib import *
exec(open(sys.argv[1]).read())
for n in sys.argv[2:]:
    b, f = R[n] if isinstance(R[n], tuple) else ('base', R[n])
    base(b); f(); shot('m-'+n); saveas(n); close(); print(n, flush=True)
