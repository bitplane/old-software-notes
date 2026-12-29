# lib.py - one drawing per fresh start of the program: python3 NN_x.py
import os,subprocess,time,sys
import cad,h
from cad import *
W=os.path.expanduser('~/work/student-cad2-data')
def start():
    subprocess.run(['bash',W+'/my/start.sh'],check=True,stdout=subprocess.DEVNULL)
    h.save(0,0); h.home(); cad.mode='H'
def make(name,fn,save_=True,keepmark=False):
    start(); new(name); fn()
    if not keepmark: none()
    shot(name+'_b')
    if save_: save(); shot(name)
    print(name,os.path.getsize(W+'/work/st/d/'+name+'.ZEI') if os.path.exists(W+'/work/st/d/'+name+'.ZEI') else 'MISSING',flush=True)
def plain(): line()    # opens the Linie box and OKs it: type 1, width 1, ends 3
def one(t,a,pre=None):
    def f():
        if pre: pre()
        tool(t); put(*a)
    return f
