#!/usr/bin/python3
# mk.py NAME.. : makes the drawings of specs.py in the running program, saves each and exports DXF
import sys,os,time
sys.dont_write_bytecode=True
import ui
from specs import S
def run(n):
    sp=S[n]
    for c in ['new','abs','none','layer 0','lt 1']+sp: ui.do(c)
    ui.do('save '+n)
    if '#nodxf' not in sp: ui.do('export %s dxf'%n)
    ok=os.path.exists(f'{ui.D}/prefix/drive_c/n/{n}.cad'); dx=os.path.exists(f'{ui.D}/prefix/drive_c/n/{n}.dxf')
    print(n,'ok' if ok else 'MISSING','dxf' if dx else 'nodxf',flush=True)
    ui.do('shot m-%s 810x612+0+72'%n)
for n in sys.argv[1:]: run(n)
