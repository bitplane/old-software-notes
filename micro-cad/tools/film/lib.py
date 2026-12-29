import sys; sys.path.insert(0, __import__("os").path.expanduser("~/work/micro-cad/scripts"))
from drive import *
def P(X, Y): return f"{424+4*X},{226-4*Y}"
def G(x1,y1,x2,y2,b=1): return f"g:{P(x1,y1)},{P(x2,y2)},{b}"
def M(X,Y): return "m:"+P(X,Y)
def do(*aa):
    for a in aa: act(a)
SETUP = ["i:erase,r","w:1","i:zoom","i:zoom","i:windows","i:windows,r","i:windows,r","i:windows,r","w:1"]

def nodim(): do("i:erase")
DRAW = {
 "floor": ["i:hv", G(-46,-28,44,-28), "i:color2", "i:erase"],
 "skid":  ["i:cube", G(-32,-28,-16,-24), "i:move", G(-16,-24,-28,-24,3), "i:color1"],
 "skid2": ["i:clone", G(-20,0,40,0)],
 "deck":  ["i:cube", G(-32,-24,-16,-22), "i:move", G(-16,-22,32,-22,3)],
 "end":   ["i:cube", G(-32,-22,-16,14), "i:move", G(-16,14,-30,14,3)],
 "end2":  ["i:clone", G(-20,0,42,0)],
 "billet":["i:cube", G(-29,-22,-13,-6), "i:move", G(-13,-6,-21,-14,3), "i:color3", "i:erase"],
 "row":   ["i:clone"] + [G(-20,4,-10,4)]*5,
 "group": ["i:find"] + sum([[M(x,-18), "H:0.8"] for x in (-29,-19,-9,1,11,21)], []),
 "stack": ["i:clone", G(0,26,1,34), G(1,34,0,42), G(0,26,1,34)],
 "window":["i:rect", G(-18,20,18,42), "i:color0", "i:erase", "i:hv", G(0,20,0,42), "i:erase", G(-18,31,18,31), "i:erase"],
 "heights":["i:hv", G(-40,-28,-40,20), G(38,-28,38,14), G(38,14,38,20)],
 "title": ["i:text,r", M(-13,-37), "c", "t:STOVE WOOD RACK", "k:Return"],
}
