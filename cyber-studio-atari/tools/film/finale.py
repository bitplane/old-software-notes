#!/usr/bin/env python3
"""finale.py - fresh Hatari recording run/finale.avi: load STOOL.3D2, then the camera, fill and Super View takes."""
import os,sys,time,json
T=os.path.dirname(os.path.abspath(__file__))
sys.argv=[sys.argv[0],'record']
exec(open(T+'/film.py').read())
# off camera: File > Load, pick STOOL.3D2 in the list, OK; then the Camera window full size
menu(87,115,46,4); c(250,259,1.5); c(220,361,8); d.shot('loaded'); k('BackSpace',5)
def frames():
    with open(W+'/run/finale.avi','rb') as f: b=f.read()
    o=b.find(b'movi')+4; n=0
    while o+8<=len(b):
        kind=b[o:o+4]; size=struct.unpack('<I',b[o+4:o+8])[0]
        if kind not in (b'00dc',b'00db',b'01wb') or size==0: break
        n+=kind!=b'01wb'; o+=8+size
    return n
def s_camera():
    c(42,57,1.5)                                   # ROTATE
    for i in range(3): c(130,81,.9)                # H
    for i in range(2): c(195,100,.9)               # V
    c(42,33,1.5)                                   # Z/P, back off so the feet fit
    for i in range(5): c(30,81,.6)
    c(450,200,6)                                   # a click in the picture, and only now it moves
def s_solid(): c(230,142,7)
def s_super(): c(55,280,13)
times={}
for i,fn in (('v',s_camera),('w',s_solid),('y',s_super)):
    f0=frames(); time.sleep(.4); fn(); time.sleep(1.5); times[i]=(f0,frames()); d.shot('f_'+i); print(i,times[i],flush=True)
json.dump(times,open(W+'/run/times_finale.json','w'))
