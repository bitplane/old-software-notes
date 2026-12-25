#!/usr/bin/env python3
"""gvf.py FILE.. - lists what is in a PrintCADD 3-D drawing. -h: also the header"""
import struct,sys
def header(b):
    H=dict(windows=[])
    for w in range(4):
        o=w*206; f=lambda a,n=1:[round(v,5) for v in struct.unpack_from('<%df'%n,b,o+a)]; h=lambda a,n=1:list(struct.unpack_from('<%dh'%n,b,o+a))
        H['windows'].append(dict(edge=f(0,4),avail=h(16)[0],active=h(18)[0],cursor=h(20)[0],routine=h(22)[0],hilite=h(24,4),pix=h(32,4),clip=h(40,4),rot=f(48,3),sincos=f(60,6),curxyz=f(84,3),curucs=f(96,3),proj=h(108)[0],view=f(110,3),zoom=f(122)[0],origin=f(126,3),x=f(138,3),y=f(150,3),z=f(162,3),aspect=f(174)[0],prevzoom=f(178)[0],vanish=f(182,2),centre=f(190,3),override=f(202)[0]))
    h=lambda a,f:[round(v,5) if isinstance(v,float) else v for v in struct.unpack_from('<'+f,b,a)]
    H['general']=dict(video=h(824,'h')[0],suf=(b[826:829],b[829:832]),div=h(832,'iff'),units=h(844,'h')[0],limits=h(846,'4f'),step=h(862,'3f'),text=h(874,'2f'),arrow=h(882,'2f'),layer=h(890,'h')[0],pad=b[892:898].hex())
    return H
def read(b,o=898,end=None):
    """[(kind, fields, series)], where series is [(code, extra, points)]"""
    S=[]
    while o+2<=len(b):
        c,=struct.unpack_from('<h',b,o)
        if c in(0,-1): S.append(('end',dict(at=o,left=len(b)-o-2),[])); break
        if c not in(30,31,32,60,61,62): S.append(('?%d'%c,dict(at=o),[])); break
        nxt,lay,x,y,z,col,sty,fg,bg,pat=struct.unpack_from('<iH3f5H',b,o+2); F=dict(at=o,next=nxt-1,layer=lay,centre=tuple(round(v,4) for v in(x,y,z)),col=col,style='%04X'%sty,fg=fg,bg=bg,pat=pat); p=o+30; R=[]
        while True:
            k,=struct.unpack_from('<h',b,p)
            if k in(4,10,11):
                n,=struct.unpack_from('<H',b,p+2); q=p+4; ex=None
                if k==10: ex,=struct.unpack_from('<H',b,q); q+=2
                if k==11: ex=tuple(round(v,4) for v in struct.unpack_from('<4f',b,q)); q+=16
                P=[tuple(round(v,4)+0 for v in struct.unpack_from('<3f',b,q+12*i)) for i in range(n)]; q+=12*n
                t=struct.unpack_from('<2H',b,q); 
                if t!=(n,k): R.append(('BAD tail',t,[]))
                R.append((k,ex,P)); p=q+4
            elif k in(33,34,63,64):
                s,k2=struct.unpack_from('<ih',b,p+2); F['end']=k; 
                if s-1!=o or k2!=k: F['BADend']=(s,k2)
                p+=8; break
            else: F['end']=k; F['open_end']=p; break
        S.append((c,F,R))
        if 'open_end' in F: S.append(('end',dict(at=p,left=len(b)-p-2),[])); break
        if p!=nxt-1: S.append(('GAP',dict(p=p,next=nxt-1),[]))
        o=nxt-1
    return S
def show(fn,hdr=False,most=5):
    b=open(fn,'rb').read(); print('==',fn,len(b))
    if hdr:
        H=header(b)
        for i,w in enumerate(H['windows']):
            if w["avail"] or i==0: print('  window',i,w)
        print('  general',H['general'])
    for k,F,R in read(b):
        print(' ',k,' '.join(f'{a}={v}' for a,v in F.items()))
        for r in R[:3]: print('      ',r[0],r[1],len(r[2]),r[2][:most],'...' if len(r[2])>most else '')
if __name__=='__main__':
    a=sys.argv[1:]; h='-h' in a
    for f in a:
        if f!='-h': show(f,h)
