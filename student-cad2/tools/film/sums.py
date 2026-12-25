#!/usr/bin/env python3
"""The sums for the hall, in metres. Says where every size comes from and checks that it adds up."""
from math import pi
IN=.0254; ok=lambda t,c: print(('ok   ' if c else 'FAIL ')+t) or c
W,H=13.5,6.15                                  # hall inside, our own
SEAT=.60; DEEP=.50                             # a place at the table (24 in); a chair with somebody on it, from the table edge back
AISLE=.90; FOOD=.75; LINE=2.1; END=1.05; EDGE=1.5; PITCH=2.4
code_line=19*IN; code_aisle=36*IN
print('one place %.2f m, source 24 in = %.2f'%(SEAT,24*IN))
ok('a chair in use reaches %.2f, the code counts %.3f'%(DEEP,code_line),DEEP>=code_line)
grid=(W,H,FOOD,LINE,END,EDGE,PITCH,SEAT,AISLE,2.4,.75,.42,.06,.18,.15,1.05,3.15)
ok('every size is a whole number of 3 cm steps',all(abs(round(v/.03)-v/.03)<1e-6 for v in grid))
print('\nlong tables'); T=(2.4,.75); rows,n=2,4
ok('4 places on 2.40 m',abs(4*SEAT-T[0])<1e-9)
s=FOOD+LINE+n*T[0]+END; ok('along: food %.2f + line %.2f + 4 tables %.2f + end %.2f = %.2f'%(FOOD,LINE,n*T[0],END,s),abs(s-W)<1e-9)
s=2*EDGE+PITCH+T[1]; ok('across: %.2f + %.2f + %.2f + %.2f + %.2f = %.2f'%(EDGE,T[1],PITCH-T[1],T[1],EDGE,s),abs(s-H)<1e-9)
ok('free along both walls behind chairs in use %.2f, marked %.2f'%(EDGE-DEEP,AISLE),EDGE-DEEP>=AISLE)
ok('aisle from the code line %.3f, wanted 36 in = %.3f'%(EDGE-code_line,code_aisle),EDGE-code_line>=code_aisle)
gap=PITCH-T[1]; need=(12+.5*max(0,-(-(n*T[0]/.3048-12)//1)))*IN
ok('between the rows, table to table %.2f, behind both chairs %.2f; from code lines %.3f, wanted %.3f for a row of %.1f m'%(gap,gap-2*DEEP,gap-2*code_line,need,n*T[0]),gap-2*code_line>=need)
ln=n*T[0]/.3048; print('rows: %.2f m = %.1f ft; 12 in + 0.5 in x %d = %.0f in = %.3f m; there is %.2f - 2 x %.3f = %.3f m'%(n*T[0],ln,-(-(ln-12)//1),need/IN,need,gap,code_line,gap-2*code_line))
ok('longest way along a row to an open end %.1f ft, both ends open, wanted 30 at most'%((n*T[0]/2)/.3048),n*T[0]/2/.3048<=30)
ok('table to wall %.2f, kitchen guideline to walk past 44 in = %.3f'%(EDGE,44*IN),EDGE>=44*IN)
print('long: %d x 8 = %d'%(rows*n,rows*n*8))
print('\nround tables'); R=.75; ring=R+DEEP; P=3.15; room=W-FOOD-LINE-END
print('edge %.2f, a place with 8 %.2f, with 10 %.2f'%(2*pi*R,2*pi*R/8,2*pi*R/10))
print('between two tables, behind the chairs %.2f'%(P-2*ring))
s=2*ring+2*P; ok('3 along need %.2f, there is %.2f'%(s,room),s<=room)
ok('4 along with the chairs back to back need %.2f, too much'%(8*ring),8*ring>room)
s=2*ring+2*2*ring*3**.5/2; ok('3 rows, even staggered and back to back, need %.2f of %.2f, too much'%(s,H),s>H)
left=(H-P-2*ring)/2; ok('as drawn %.2f is left along each wall, not enough for %.2f'%(left,AISLE),left<AISLE)
print('round: 6 x 8 = 48; 6 x 10 = 60, but at %.2f a place'%(2*pi*R/10))
print('\nwanted 60: round',48>=60,', long',64>=60,', to spare',64-60)
