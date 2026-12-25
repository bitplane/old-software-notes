# verify.py LIST - compares a drawing, listed by mpg.py, with the planned numbers in geo.py
import re,sys
from geo import *
def ends(s): return [q for p in s for q in (p[1:] if p[0]=='c' else [p])]
Z=(-40,-27.5)
def pts(l): return {(round((float(x)-Z[0])/2,2),round((float(y)-Z[1])/2,2)) for x,y in re.findall(r'\d+\((-?[\d.]+),(-?[\d.]+)\)',l)}
L=[l for l in open(sys.argv[1]).read().split('\n')[1:] if l]; A=[pts(l) for l in L]; h=float(sys.argv[2]) if len(sys.argv)>2 else 0
M=lambda s:right(ends(s),0,h)
for n,s in dict(body=ends(BODY+CAV),cup=M(CUP+CUPH),cup_copy=right(CUP+CUPH,80,33),washer=M(WASH+WASHH),washer_copy=right(WASH+WASHH,80,14),screw=M(SCREW),spindle=M(SPIN),handle=M(HANDLE),bonnet=BON,bonnet_left=mir(BON),nut=NUT,nut_left=mir(NUT),seat=right(SEAT,80,-4),seat_left=right(mir(SEAT),80,-4),water_pipe=WIN,packing=PACK,packing_left=mir(PACK),**({'water_open':ends(WOPEN)} if h else {})).items():
    w={(round(x,2),round(y,2)) for x,y in s}; b=min(A,key=lambda a:len(a^w)); print(n,'exact' if b==w else f'differs: only planned {sorted(w-b)}, only drawn {sorted(b-w)}')
print('thread',sorted(min(p) for l,p in zip(L,A) if l.strip().startswith('line')))
