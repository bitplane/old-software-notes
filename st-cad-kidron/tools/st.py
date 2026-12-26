"""st.py - helpers for ST CAD on top of h.py: cmd(text), left/right clicks, waiting for a still picture"""
from h import *
import h
def cmd(t,wait=.5): typ(t); time.sleep(.1); key('Return'); time.sleep(wait)
def L(x,y): move(x,y); press(1,.12); time.sleep(.25)
def R(x,y): move(x,y); press(3,.12); time.sleep(.25)
def start():
    "from the credits box to the empty drawing, in high resolution"
    L(316,239); time.sleep(1); L(362 if os.environ.get("MEDIUM") else 276,236); time.sleep(1)
def save(n): cmd('save',.6); cmd(n,1.5); move(*[q+3 for q in pos()])
def load(n): cmd('load',.6); cmd(n,1.5)
def opt(c,*v):
    cmd(c,.4)
    for q in v: cmd(str(q),.4)
def two(c,x,y,x2,y2): cmd(c); L(x,y); R(x2,y2)
def size(n):
    p=D+'/c/STCAD/'+n; print(n,os.path.getsize(p) if os.path.exists(p) else 'none',flush=True)
