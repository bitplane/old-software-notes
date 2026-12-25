from cad import *
import cad
def view(f,x=0,y=0,e=None):
    cad.U=f*10; cad.X0,cad.Y0=x,y; cad.EMPTY=e or ((606,143) if f==3 else (600,340))
FP={3:(341,222),1:(243,238),.6:(243,206)}
def factor(f): do('i:Z,5','l:%d,%d'%FP[f],'k:Return','w:1.2'); view(f)
def page(): do('i:Z,2','w:1.2')
def place(x,y,dx,dy): 'take the copy at x,y, by itself, and move it'; none(); pick(x,y); drag(x,y,dx,dy)
def group(name,first,*more):
    none(); pick(*first)
    for m in more: add(*m)
    do('w:.3'); macro(name)
def fboxes(*a):
    for b in a: put(*b); none()

A,B=3300,1800      # the inner corner of the hall. 1000 units are a metre; the grid is 15 cm, and 3 cm for the chairs
def I(*v): return tuple(q+(A,B)[k%2] for k,q in enumerate(v))
c=lambda x,y,X,Y: put(*I(x,y),*I(X,Y))

