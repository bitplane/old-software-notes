# draw.py BATCH : make the drawings of one batch in one MAME session.  run inside the box.
# Positions are DR Draw page units (grid 0.25, snap on), so they are what the file should hold.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dr import *

ADD = dict(text=0, poly=1, circ=2, arc=3, line=4, mrkr=5, bar=6)
EDIT = dict(add=0, chng=1, sel=2, move=3, copy=4, undl=5, dele=6)
CHNG = dict(styl=0, view=1, scal=2, lout=3, colr=4, grid=5, rdrw=6)

def cmd(s, name, q=4): s.home(); s.m1(EDIT[name], q)
def add(s, kind): cmd(s, 'add'); s.m2(ADD[kind])
def line(s, *p, kind='line'):
    add(s, kind)
    for i, x in enumerate(p):
        s.at(*x, q=3)
        if i % 20 == 19: s.w(15)        # the program writes a record here; a PICK made meanwhile is lost
    s.done(8)
def poly(s, *p): line(s, *p, kind='poly')
def mrkr(s, *p): line(s, *p, kind='mrkr')
def bar(s, a, b): add(s, 'bar'); s.at(*a); s.at(*b, q=8)
def circ(s, c, r, fill=0): add(s, 'circ'); s.at(*c); s.at(*r); s.m2(fill, q=10)
def arc(s, c, a, b, fill=0): add(s, 'arc'); s.at(*c); s.at(*a); s.at(*b); s.m2(fill, q=10)
def text(s, p, t): add(s, 'text'); s.at(*p); s.a('T ' + t, 'W 3', 'K Return', 'Q 6'); s.done(6)
def chng(s, what): cmd(s, 'chng'); s.m2(CHNG[what])
def fill(s, i): chng(s, 'styl'); s.pick(int(87 + 45.7 * i) // 2 * 2, 53, 10)      # 14 fill patterns
def strip5(s, i): chng(s, 'styl'); s.pick(128 + 128 * i, 53, 10)                 # 5 line types / 5 markers
def tstyle(s, i): chng(s, 'styl'); s.pick(XS[i], 53, 15)                 # Mach Simp Comp Ital
def colr(s, i): chng(s, 'colr'); s.pick(104 + 80 * i, 53, 10)
def grid(s, i): chng(s, 'grid'); s.m2(i, q=25)
def lout(s, i): chng(s, 'lout'); s.m2(i, q=25)
def view(s, i): chng(s, 'view'); s.m2(i, q=20)
def sel(s, a, b): cmd(s, 'sel'); s.at(*a); s.at(*b); s.done(8)
def move(s, a, b): cmd(s, 'move'); s.at(*a); s.at(*b); s.done(10)
def copy(s, a, *to):
    cmd(s, 'copy'); s.at(*a)
    for p in to: s.at(*p, q=3)
    s.done(10)
def delete(s): cmd(s, 'dele', 8)
def undel(s): cmd(s, 'undl', 8)
def scal(s, a, b, uni=None):
    chng(s, 'scal')
    if uni is not None: s.m2(uni, q=5)
    s.at(*a); s.at(*b); s.done(15)

def finish(s, new=None):
    s.home(); s.done(8)                 # edit menu -> main menu
    s.home(); s.m1(3, 4)                # Save
    if new: s.a('T ' + new, 'W 2')
    s.a('K Return', 'Q 20', 'W 15', 'Q 10')

def batch(name, jobs, dsk='draw.dsk'):
    s = S()
    for j in jobs:
        kind, cp = j[0], j[1]
        if kind == 'new':
            s.cre(cp); j[2](s); s.snap(cp); finish(s)
        elif kind == 'from':           # ('from', newname, base, fn) : recall base, change, save as new
            s.rec(j[2]); j[3](s); s.snap(cp); finish(s, cp)
        elif kind == 'again':          # ('again', name, fn) : recall, change, save under the same name (.BAK)
            s.rec(cp); j[2](s); s.snap(cp + '-again'); finish(s)
    run(name, s, dsk=dsk, limit=1500)
