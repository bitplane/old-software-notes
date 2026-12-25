# plan.py FILE... - read walls, openings, rooms, roofs, texts and storeys out of a version 7 .bmf
import sys, os, struct, math; sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import fp
U=struct.unpack_from
def D(b,p,n=1): return U(f'<{n}d',b,p)
def ptr(b,p): return U('<IHH',b,p)
def name(b,p): n=U('<I',b,p)[0]; return b[p+4:p+4+n].decode('latin1','replace')
r=lambda t: tuple(round(x,2)+0 for x in t)
def walls(b):
    p=0
    while (p:=b.find(b'\2\0\1\0',p+1))>0:
        st,one=U('<II',b,p+4) if p+12<len(b) else (0,0)
        if one!=1 or not 0<st<99 or b[p+12:p+20]!=b'\0'*8: continue
        w=U('<I',b,p-4)[0]; q=p
        while True:                                     # the place: type, start, angle, part
            q=b.find(b'\1\0\1\0',q+1)
            if q<0 or b[q+52:q+56]==b'\3\0\1\0': break
        if q<0: continue
        x,y,z,a,e=D(b,q+4,5); t=U('<I',b,q-4)[0]; part=U("<I",b,q+48)[0]
        s=struct.pack('<IHH',w,2,1); k=b.find(s,q+52)     # the part names its wall
        if k<0: continue
        n=b.find(b'\1\0\4\0',k)
        yield dict(no=w,storey=st,type=t,x=x,y=y,z=z,angle=a,part=part,at=p-4,k=k)
def openings(b):
    for kind,nm in ((18,'window'),(19,'door'),(83,'entry door')):
        for first in range(1,20):
            s=struct.pack('<HH',first,kind); p=-1
            while (p:=b.find(s,p+1))>0:
                if p+36<len(b)-8 and b[p+40:p+44]==b'\2\0\1\0' and 0<U('<I',b,p-4)[0]<9999: yield nm,U('<I',b,p-4)[0],D(b,p+4,3),U('<I',b,p+36)[0],p-4
if __name__=='__main__':
    for f in sys.argv[1:]:
        d,i,b,u=fp.body(f); print('==',os.path.basename(f))
        for w in walls(b):
            k=w['k']; q=b.find(b'\4\0\1\0',k); q2=b.find(b'\4\0\1\0',q+4)
            print(f"  wall {w['no']} storey {w['storey']} type {w['type']} start {r((w['x'],w['y'],w['z']))} angle {math.degrees(w['angle']):.2f}", 'nodes',U('<I',b,q-4)[0],U('<I',b,q2-4)[0] if q2-q<200 else '-')
        for o in openings(b): print('  ',o[0],'type',o[1],'along, across, up',r(o[2]),'in wall',o[3],hex(o[4]))
