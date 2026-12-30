#!/usr/bin/env python3
"""after a take: restart, reopen the saved traverse (picture), write DXF and Ver 1 copies, reopen the map (picture)"""
import os, sys, subprocess
T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, T)
import drv
subprocess.run(['bash', T + '/stop.sh']); subprocess.run(['bash', T + '/start.sh'], check=True)
drv.home()
def do(name, *steps):
    for s in steps: drv.step(s); drv.time.sleep(.5)
    drv.shot(name)
do('x1', 'c 786 12', 's 2', 'k ctrl+o', 's 5', 't creek.db1', 'k Return', 's 6', 'c 632 77', 's 2')
do('x2', 'c 28 31', 's 1', 'k a', 's 5', 't creekv1', 'c 420 276', 's 2')
