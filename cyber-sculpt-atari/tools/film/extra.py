#!/usr/bin/env python3
"""extra.py save|reopen - not filmed. save: draws the film's six sections again and saves them as TEAL.CS1 from the Sectional box.
reopen: after a fresh start, loads TEAL.CS1 and then TEAL.3D2 and takes a still of each."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film as F
def save():
    old=F.Film.field
    def field(s,x,y,t):
        old(s,x,y,t); s.c(126,247,after=1.0); s.file('TEAL.CS1'); s.w(1.0); s.s(); s.run('cs1'); sys.exit()
    F.Film.field=field; F.model()
def reopen():
    h=F.Film(); h.w(1.0); h.c(287,232,after=1.3)
    h.m(F.TOOLS,8); h.m(147,60,.6); h.c(155,91,after=1.0); h.c(126,231,after=1.0); h.file('TEAL.CS1'); h.w(1.0); h.s(); h.d(295,169,after=2.3); h.c(588,302,after=1.0); h.s(); h.c(448,353,after=1.4); h.c(398,313,after=1.0)
    h.m(F.FILE,8); h.w(.5); h.c(100,43,after=1.0); h.file('TEAL.3D2'); h.w(1.0); h.menu(F.TOOLS,27); h.w(1.0)
    h.c(477,267,after=.7); h.c(571,302,after=1.5); h.c(522,319,after=1.2); h.s(); h.run('reopen')
def tmp():
    h=F.Film(); h.w(1.0); h.c(287,232,after=1.3)
    h.m(F.TOOLS,8); h.m(147,60,.6); h.c(155,91,after=1.0); h.c(126,231,after=1.0); h.file('TEAL.CS1'); h.w(1.0)
    h.d(295,169,after=2.3); h.c(534,336,after=1.0); h.file('TEALC.TMP'); h.w(1.0); h.s(); h.run('tmp')
def tmpopen():
    h=F.Film(); h.w(1.0); h.c(287,232,after=1.3); h.m(F.TOOLS,8); h.c(155,59,after=1.5)
    h.c(420,336,after=1.0); h.file('TEALC.TMP'); h.w(1.0); h.c(588,302,after=1.0); h.s(); h.run('tmpopen')
if __name__=='__main__': globals()[sys.argv[1]]()
