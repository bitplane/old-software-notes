#!/usr/bin/env python3
"""raddump.py FILE... - lists every object of Rad CAD drawings, as far as the layout is known, or --svg OUT FILE draws one"""
import struct,sys
def objects(b):
    w,h,n=struct.unpack_from('<3H',b,0); o=6; out=[]
    while o<len(b):
        k,last,np_,per,l,t,r,bt=struct.unpack_from('<8H',b,o); c=struct.unpack_from('<4f',b,o+16); mid=b[o+32:o+72]; undo=struct.unpack_from('<H',b,o+72)[0]
        p=[struct.unpack_from('<4f',b,o+74+16*i) for i in range(np_)]; out.append(dict(off=o,kind=k,last=last,n=np_,per=per,box=(l,t,r,bt),centre=c,mid=mid,undo=undo,pts=p)); o+=74+16*np_
    return (w,h,n),out,o-len(b)
if __name__=='__main__':
    for f in sys.argv[1:]:
        head,obs,rest=objects(open(f,'rb').read()); print(f,'header',head,'objects read',len(obs),'left over',rest)
        for i,o in enumerate(obs):
            m=o['mid']; print(f" {i} @{o['off']} kind {o['kind']} last {o['last']} n {o['n']} per {o['per']} box {o['box']} centre",[round(v,2) if abs(v)<1e6 else 'big' for v in o['centre']],'undo',o['undo'])
            print('    u16',struct.unpack('<20H',m),'\n    f32',[f'{v:.4g}' for v in struct.unpack('<10f',m)])
            print('    ',' '.join('(%s)'%','.join(f'{v:g}' for v in p) for p in o['pts'][:12]),'...' if o['n']>12 else '')
