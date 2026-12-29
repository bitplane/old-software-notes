# extra ops for the proof run: m@x,y / x@x,y = steer then a short press
import sys, os; sys.path.insert(0, os.path.expanduser('~/work/cpc-amx-3d-zicon/kit')); from zp import *
for a in sys.argv[1:]:
    op, _, arg = a.partition(':')
    if op in ('m', 'x', 'z'):
        k = {'m': 'Next', 'x': 'x', 'z': 'z'}[op]
        if arg: x, y = map(int, arg.split(',')); print(op, 'at', goto(x, y, tol=5))
        key(k, float(os.environ.get('P','.12'))); time.sleep(float(os.environ.get('W','1.5')))
    elif op == 'shot': grab(arg)
    elif op == 'wait': time.sleep(float(arg))
    elif op == 'key': key(arg, .08); time.sleep(.4)
