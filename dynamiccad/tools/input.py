"""Drive the hidden DynamicCAD session with relative mouse moves and keys."""
import os
import shutil
import subprocess
import sys

if len(sys.argv) < 3:
    sys.exit('usage: input.py DISPLAY ACTION...')
display = sys.argv[1]
if display not in {f':{number}' for number in range(690, 700)}:
    sys.exit('use one of the assigned hidden displays :690 to :699')
xte = os.environ.get('DYNAMICCAD_XTE') or shutil.which('xte')
if xte is None:
    sys.exit('set DYNAMICCAD_XTE to the path of xte')
env = {**os.environ, 'DISPLAY': display}
subprocess.run(['xdpyinfo'], env=env, stdout=subprocess.DEVNULL,
               check=True, timeout=2)
actions = []
def add(command, delay=150000):
    actions.extend([command, f'usleep {delay}'])
def move(dx, dy):
    while dx or dy:
        x = max(-95, min(95, dx))
        y = max(-95, min(95, dy))
        add(f'mousermove {x} {y}', 35000)
        dx -= x
        dy -= y
    actions.append('usleep 150000')
def corner():
    move(-780, -625)
def click():
    add('mousedown 1', 90000)
    add('mouseup 1')

for action in sys.argv[2:]:
    kind, _, value = action.partition(':')
    if kind == 'menu':
        title, row = value.split(',')
        corner()
        x = {'file': 24, 'parameters': 89, 'plot': 174}[title]
        add('mousedown 3')
        move(x, 4)
        move(24 if title == 'file' else 30, 10 * int(row) - 1)
        add('mouseup 3', 420000)
    elif kind == 'point':
        x, y = map(int, value.split(','))
        corner()
        move(round((x-85)/1.355), round((y-56)/1.38))
    elif kind == 'move':
        move(*map(int, value.split(',')))
    elif kind == 'click':
        click()
    elif kind == 'key':
        for key in value.split(','):
            add(f'key {key}')
    elif kind == 'type':
        for char in value:
            add(f'str {char}', 45000)

subprocess.run([xte], input='\n'.join(actions)+'\n',
               text=True, env=env, check=True, timeout=30)
