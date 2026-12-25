#!/usr/bin/env python3
"""sums.py - the corner shoe's sizes and the checks behind the film. Millimetres."""
from math import *
IN=25.4
BAR=1.5*IN                      # a dry two-by-two, dressed: PS 20-25, 2 in nominal = 1-1/2 in (38.1)
SOCKET,DEEP,WALL=40,48,6        # opening, depth, wall. This drawing's own
SOLID=52; ARM=SOLID+DEEP        # the solid corner is as wide as the arm
HOLE=7; LAG=IN/4; LAGLEN=4*IN; HEADAF=7/16*IN; WASHER=1.65  # quarter-inch lag, 7/16 head (maker's datasheet); hole is this drawing's own
LEAST=WALL                      # least metal between the holes: as thick as the socket walls. This drawing's own rule
def ck(t,v,lim,up=False): ok=v<=lim if up else v>=lim; print(('ok  ' if ok else 'BAD ')+f'{t}: {v:.2f} ({"at most" if up else "at least"} {lim:.2f})'); assert ok
assert SOLID==SOCKET+2*WALL
def gap(a,b):
    """least distance between the walls of two holes at right angles, one level a, the other level b: axes' distance less both radii. Checked by brute force."""
    g=abs(a-b)-HOLE
    pts=[]
    for i in range(-40,41):
        for j in range(-40,41): pts.append(sqrt((i/4)**2+(j/4)**2+(a-b)**2))   # points of the two axes near the crossing
    assert abs(min(pts)-HOLE-g)<1e-9
    return g
for a,b,t in ((0,0,'both in the middle'),(0,-8,'one moved by 8'),(8,-8,'both moved by 8')): print(f'{t}: {abs(a-b)} between centers, less {HOLE/2} and {HOLE/2}, leaves {gap(a,b):+.1f}', 'run into each other' if gap(a,b)<0 else 'too thin' if gap(a,b)<LEAST else 'enough')
ck('metal between the holes at the end',gap(8,-8),LEAST)
ck('hole center to the outside, which the sheet must say',SOLID/2-8,18); ck('and at most',SOLID/2-8,18,True)
ck('metal from a hole to the outside',SOLID/2-8-HOLE/2,2*WALL)
ck('play of the bar in its socket, both sides together',SOCKET-BAR,1.5)
ck('wood beside the screw, bar pushed over as far as it goes',BAR/2-8-(SOCKET-BAR)/2,1.5*LAG)
ck('screw loose in its hole',HOLE-LAG,.5)
inwood=LAGLEN-WASHER-SOLID; ck('screw in the wood',inwood,1.75*IN); ck('screw in the wood, less than the bar\'s end in the socket',inwood,DEEP+.1,True)
thread=LAGLEN/2+IN/2; ck('thread reaches through all of that',thread,inwood)     # half the length and half an inch: ASME B18.2.1 as quoted by Engineers Edge
ck('washer (5/8) sits flat, to the nearest edge',18-5/8*IN/2,5)
ck('corner of a sharp two-by-two clears a corner of radius 2 in the socket: its distance to the arc',2-hypot(BAR/2-(SOCKET/2-2),BAR/2-(SOCKET/2-2)),.4)
V=(2*ARM*SOLID-SOLID**2)*SOLID-2*SOCKET**2*DEEP-2*pi*HOLE**2/4*SOLID+(1-pi/4)*12**2*SOLID
if gap(0,0)<0: print(f'volume {V/1000:.1f} cm3 (the two holes in the middle share {16*3.5**3/3/1000:.2f}), at 2.65 g/cm3 {V*2.65e-6:.3f} kg')
print('order of assembly: a shoe on each end of two bars, the other two bars into one pair, then the other pair pushed on. Every move is along a bar.')
