#!/usr/bin/env python3
# go.py X0 Y0 X Y : key steps that move the cross from (X0,Y0) to (X,Y), screen pixels of the 768x272 MAME picture
def moves(x0,y0,x,y):
    out=[]
    for d,step,fine,neg,pos in ((x-x0,20,2,'←','→'),(y-y0,10,1,'↑','↓')):
        n=abs(d); k=pos if d>0 else neg
        c,r=divmod(n,step)
        out+=['K '+k]*c
        out+=['K Shift+'+k]*(r//fine)
    return out
