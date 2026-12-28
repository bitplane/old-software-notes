#!/usr/bin/env python3
"""mk.py: type measurements into the Deluxe demo's four boxes (main window showing, inches).
usage: mk.py BOX=v1,v2,...  where BOX is front, back, sleeve or pants ('-' leaves a field alone)"""
import subprocess, sys, time, os
import pp

BUTTON = {'front': (611, 367), 'back': (611, 400), 'sleeve': (611, 432), 'pants': (611, 465)}
for arg in sys.argv[1:]:
    box, vals = arg.split('=')
    pp.click(*BUTTON[box])
    time.sleep(0.8)
    for i, v in enumerate(vals.split(',')):
        if i:
            pp.xdo('key', 'Tab')
            time.sleep(0.15)
        if v != '-':
            pp.xdo('type', '--delay', 60, v)
            time.sleep(0.2)
    pp.shot('mk-' + box)
    pp.xdo('key', 'Return')
    time.sleep(1)
    pp.wins()
