# pcf2.py FILE [-s] [-f] - lists a ProtoCAD 3D drawing (.PCF) in the units the program shows. -s: the settings too, -f: all points
import sys,struct
def real(b): return 0.0 if b[0]==0 else (-1 if b[5]&128 else 1)*(1+int.from_bytes(b[1:6],'little')%(1<<39)/2**39)*2.0**(b[0]-129)
def ints(b,k=1000): return [c/k for c in struct.unpack(f'<{len(b)//4}i',b[:len(b)//4*4])]
def pts(b): v=ints(b); return [tuple(v[i:i+3]) for i in range(0,len(v)-2,3)]
def recs(d):
    assert d[:14]==b'\rPC3D DRAWING\x1a',d[:14]; p=14
    while p<len(d): t,n=struct.unpack_from('<HH',d,p); yield p,t,d[p+4:p+4+n]; p+=4+n
    assert p==len(d),'does not end on the last byte'
def f(p): return '('+','.join(f'{c:g}' for c in p)+')'
KIND={1:'line',2:'line through points',4:'bezier (end, control, end)',14:'outline',17:'spline (control points)',29:'triangle'}
def show(d,settings=False,full=False):
    body=False; k=0
    for p,t,b in recs(d):
        if t==255 and not body: body=True; continue
        if not body:
            if settings:
                if t==97: print('layer',struct.unpack('<H',b[:2])[0],b[3:3+b[2]],'rgb',struct.unpack('<HHH',b[15:21]),'visible',b[21],'protected',b[22])
                elif t==17: v=ints(b[:60]); print('grid',v[:3],'snap',v[3:6],'max',v[6:9],'min',v[9:12],'last point',v[12:15],'V',real(b[60:66]),'D',ints(b[66:70]))
                elif t==16: print('view R,Y,T',[x/10 for x in struct.unpack('<3h',b[:6])],'then',struct.unpack('<26h',b[6:58]))
                elif t==112: print('text: layer',b[0],b[1:3].hex(' '),'height,width',ints(b[3:11]),'reals',real(b[11:17]),real(b[17:23]))
                else: print('set',t,b.hex(' '))
            continue
        k+=1; w=f'{k:3} type {t:2} '
        if t in(23,25,26): print(w,{23:'group of',25:'bound, parts:',26:'patch, edges:'}[t],struct.unpack('<H',b[:2])[0],b[2:].hex(' ')); continue
        w+=f'layer {b[0]:2} '
        if t==27: print(w,'text',f(pts(b[1:13])[0]),'height, width',ints(b[13:21]),'reals',[round(real(b[21+6*i:27+6*i]),4) for i in range(3)],b[40:40+b[39]]); continue
        if t==24: m,n=struct.unpack('<HH',b[1:5]); q=pts(b[5:]); w+=f'mesh {m} x {n}'+('' if len(q)==m*n else ' WRONG SIZE')
        elif t in KIND: q=pts(b[3 if t==29 else 1:]); w+=KIND[t]+(' closed' if t in(2,14) and q[0]==q[-1] else '')
        else: print(w,'UNKNOWN',b.hex(' ')); continue
        print(w,len(q),'points',' '.join(map(f,q if full or len(q)<9 else q[:4]+q[-2:])))
if __name__=='__main__': show(open(sys.argv[1],'rb').read(),'-s' in sys.argv,'-f' in sys.argv)
