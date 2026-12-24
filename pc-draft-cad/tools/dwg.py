# dwg.py FILE - lists everything in a PC-Draft-CAD drawing (.DWG), by the layout in format.md. Run it with python3 -I
import struct,sys
TYPES={0:'point',1:'line',2:'dline',3:'box',4:'circle',5:'arc',6:'ellipse',7:'text',8:'hdim',9:'vdim',10:'conic',11:'fill',12:'type12',13:'multiline',14:'spline'}
name=lambda b:b.split(b'\0')[0].decode('latin1')
def objects(b,p,n,out):
    for i in range(n):
        nm,ne,num,*box=struct.unpack_from('<9sHH4h',b,p); out(f'object {i+1} @{p} name={name(nm)!r} raw={nm.hex()} elements={ne} number={num} box={box}'); p+=21
        for j in range(ne):
            t=struct.unpack_from('<H',b,p)[0]; raw=b[p:p+18]
            if t==7:
                x,y,ln,ang,off,seg,z,size,one=struct.unpack_from('<hhBHHHBHH',b,p+2); txt=b[p+18:p+18+ln]
                out(f'   {j+1} @{p} text at {x},{y} len={ln} angle={ang} address={seg:04x}:{off:04x} z={z} size={size} last={one} {txt!r}'); p+=18+ln; continue
            if t in(13,14):
                x,y,off,seg,z,k,st,w=struct.unpack_from('<hhHHBHxHh',b,p+2); q=struct.unpack_from(f'<{2*k}h',b,p+18)
                out(f'   {j+1} @{p} {TYPES[t]}({t:#x}) {x},{y} points={k} address={seg:04x}:{off:04x} z={z} style={st:#x} width={w} {list(zip(q[::2],q[1::2]))}'); p+=18+4*k; continue
            x1,y1,x2,y2=struct.unpack_from('<4h',b,p+2); ex=b[p+10:p+14]; st,w=struct.unpack_from('<Hh',b,p+14)
            out(f'   {j+1} @{p} {TYPES.get(t,t)}({t:#x}) {x1},{y1} {x2},{y2} extra={ex.hex()} f={struct.unpack("<f",ex)[0]:.5g} hh={struct.unpack("<hh",ex)} style={st:#x} width={w}'); p+=18
    return p
def drawing(b,out=print):
    nm,nl,no,cur,sc=struct.unpack_from('<9sHHHf',b,0); out(f'drawing name={name(nm)!r} raw={nm.hex()} layers={nl} objects={no} u13={cur} scale={sc:.6g}')
    v=[struct.unpack_from('<8h',b,19+i*16) for i in range(10)]
    for i in range(10):
        if i==0 or v[i]!=v[i-1]: out(f'view {i+1}: w,h={v[i][:2]} x={v[i][2:4]} y={v[i][4:6]} base={v[i][6:]}')
    out(f'extents: '+str(struct.unpack_from('<4h',b,179)))
    p=187
    for i in range(nl):
        nm,on,z,n=struct.unpack_from('<9sHHH',b,p); out(f'layer {i+1} @{p} name={name(nm)!r} raw={nm.hex()} on={on} zero={z} placed={n}'); p+=15
        for j in range(n): x,y,s,a,o=struct.unpack_from('<hhfHH',b,p); out(f'   place object {o} at {x},{y} scale={s:.6g} turn={a}'); p+=12
    p=objects(b,p,no,out); out(f'end {p} of {len(b)}  rest={b[p:].hex()}')
if __name__=='__main__': drawing(open(sys.argv[1],'rb').read())
