"""go.py "click 10 20" "drag 1 2 3 4" "key ctrl+s" "type text" "shot name" - one-off steps, no log"""
import sys; from rec import *
r = Rec()
for a in sys.argv[1:]:
    op, _, rest = a.partition(' ')
    if op == 'type': r.type(rest)
    elif op == 'key': r.key(*rest.split())
    elif op == 'shot': r.settle(.4); r.last = grab(); r.last.save(f'{W}/shots/{rest}.png')
    elif op == 'wait': time.sleep(float(rest))
    elif op == 'r': r.click(*map(int, rest.split()), b=3)
    elif op == 'd': r.click(*map(int, rest.split()), n=2)
    elif op == 'cdrag': r.drag(*map(int, rest.split()), mod='ctrl')
    else: getattr(r, op)(*map(int, rest.split()))
