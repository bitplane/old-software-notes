"""go.py "c X Y" "drag x0 y0 x1 y1" "key ctrl+s" "type text" "shot name" "wait 2" """
import sys, time, subprocess; from rec import *
r = Rec()
def run(a):
    op, _, rest = a.partition(' ')
    if op == 'type': subprocess.run(['xdotool','type','--delay','35','--',rest]); time.sleep(.3)
    elif op == 'key': r.key(*rest.split())
    elif op == 'shot': r.settle(.4); grab().save(f'{W}/shots/{rest}.png')
    elif op == 'wait': time.sleep(float(rest))
    elif op == 'c': r.click(*map(int, rest.split()))
    elif op == 'r': r.click(*map(int, rest.split()), b=3)
    elif op == 'd': r.click(*map(int, rest.split()), n=2)
    elif op == 'move': r.move(*map(int, rest.split()))
    elif op == 'drag': r.drag(*map(int, rest.split()), steps=5)
    elif op == 'cdrag': r.drag(*map(int, rest.split()), mod='ctrl', steps=5)
    elif op == 'wins': print(subprocess.check_output(['wmctrl','-l'], text=True))
    else: raise SystemExit('? '+a)
if __name__ == '__main__':
    for a in sys.argv[1:]: run(a)
