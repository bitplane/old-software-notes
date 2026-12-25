# taking a macro apart: from outside, and after going into it
from cad import *
new('AUFGEL'); do('i:M,1','w:1.5','k:Escape','t:VENTIL.ZEI','k:Return','w:2'); none()
pick(500,300); down(); none(); shot('j1'); do('i:M,6','w:1','s:j2','k:Return','w:1.2'); shot('j3'); do('i:M,11','w:.8'); none(); shot('j4')
at(900,500); do('w:.4'); shot('j5'); none(); save(); shot('j6')
