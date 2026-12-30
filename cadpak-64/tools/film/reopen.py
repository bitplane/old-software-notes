"""A fresh start of the program (boot.py's steps), the same paper and scale, then the saved drawing is restored."""
from cp import *
b=Cad(); b.cmd(0x81); b.setirq(); b.wait(4)
b.type('load"kbcadpak-64",8{R}'); b.until(r'ready\.[\s\S]*loading[\s\S]*ready',300,1); b.type('run{R}'); b.until('selection',600,1); b.wait(1); b.type('3{R}'); b.until('mall',600,1); b.wait(1); b.type('s'); b.wait(2)
b.type('{R}'); b.wait(2); b.type('{R}'); b.wait(2); b.type('in{R}',.3); b.wait(2); b.type('16{R}',.3); b.until('screen2=',120); b.wait(2)
b.mm('di','validate'); b.type('u'); b.until('dev'); b.wait(1.5); b.type('9{R}',.4); b.wait(2); b.type('r'); b.until('name'); b.wait(1.5); b.type('hoe{R}',.35); b.wait(2); b.until('screen2=',120); b.wait(1)
b.real('F7',.1,.5); b.until(None); b.wait(1); b.png('reopened'); print('OK reopened')
