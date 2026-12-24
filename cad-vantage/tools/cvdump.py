# cvdump.py FILE... - lists what is in CAD Vantage 1.00 drawings, and complains about any byte it can't place
import struct,sys,math
def dump(fn,out=print):
    b=open(fn,'rb').read(); p=0
    def u(f):
        nonlocal p; r=struct.unpack_from('<'+f,b,p); p+=struct.calcsize('<'+f); return r if len(r)>1 else r[0]
    out(f'== {fn} {len(b)} bytes'); ver=u('30s'); out(f' version {ver}'); out(' scale %r view %r %r %r %r'%u('5d')); out(' more '+b[p:p+32].hex()); p+=32
    n=lambda v:f'{v:.6g}'
    while p<len(b):
        o=p; t=u('h')
        if t in(4,5): out(f' {o:#x} type {t} name {u("7s")}'); continue
        if t==13:
            i=u('h'); lf=b[p:p+50]; p+=50; h,w,e,r,wt,it,ul,so,cs,op,cp,q,pf=struct.unpack_from('<5h8B',lf); face=lf[18:].split(b'\0')
            out(f' {o:#x} FONT {i} h{h} w{w} esc{e} ori{r} wt{wt} it{it} ul{ul} so{so} cs{cs} prec{op},{cp} q{q} pf{pf:#x} {face[0]} junk {lf[18+len(face[0])+1:].hex()}'); continue
        if t==0: out(f' {o:#x} END'); continue
        if t not in(1,2,6,7,8): out(f' {o:#x} UNKNOWN type {t}: '+b[o:o+64].hex()); break
        r=u('h'); c=u('I'); x,y=u('2d'); s=f' {o:#x} '+{1:'LINE',2:'ARC',6:'CIRCLE',7:'POINT',8:'TEXT'}[t]+f' res{r} col{c:#08x} ({n(x)},{n(y)}) '
        if t==1: lt,w,a,d=u('h3d'); s+=f'({n(a)},{n(d)}) type{lt} width{n(w)}'
        if t==2: lt,w,a,e,R=u('h4d'); s+=f'r{n(R)} {n(math.degrees(a))}..{n(math.degrees(e))} type{lt} width{n(w)}'
        if t==6: lt,w,R=u('h2d'); s+=f'r{n(R)} type{lt} width{n(w)}'
        if t==7: lt,w=u('hd'); s+=f'shape{lt} size{n(w)}'
        if t==8: f,h,a,o2,j,l=u('h3d2h'); s+=f'font{f} height{n(h)} angle{n(math.degrees(a))} orient{n(math.degrees(o2))} just{j:#x} len{l} {b[p:p+l]!r}'; p+=l
        out(s)
if __name__=='__main__':
    for f in sys.argv[1:]: dump(f)
