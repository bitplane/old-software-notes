# mpg.py - reads a CAD/DRAW 1 drawing (.MPG) as far as our own drawings explain it; our own code, for checking the format notes
import struct
KIND={1:'line',2:'zigzag',4:'polyline',5:'triangle',6:'quadrangle',7:'polygon',8:'polygon3',0xa:'circle',0xb:'circle3',0xc:'arc',0xd:'arc3',0xe:'sector',0xf:'ring',0x10:'ringsector',0x14:'ellipse',0x15:'ellarc',0x16:'ellsector',0x17:'ellring',0x18:'ellringsector',0x19:'parabola',0x1a:'parabola3',0x1e:'bezier',0x1f:'spline',0x20:'outline',3:'hatch',0x28:'mark',0x32:'dimline',0x33:'dimarcline',0x34:'dimension',0x35:'dimangle',0x36:'dimarclen'}
class Obj: pass
def points(b):
    p=0; out=[]
    while p+18<=len(b):
        t,x,y=struct.unpack_from('<H2d',b,p); out.append((t&0x7fff,x,y)); p+=18
        if t&0x8000: break
    return out,b[p:]
def objects(d,o,end):
    while o<end:
        a,b,c,sz,hd=struct.unpack_from('<4IH',d,o); r=Obj(); h=d[o:o+hd]; r.at=o; r.size=sz; r.hd=hd; r.links=(a,b,c)
        r.box=struct.unpack_from('<4d',h,18); r.pre=h[50:60]; r.kind,=struct.unpack_from('<H',h,60); r.mid=h[62:68]
        r.line,r.fg,r.bg=h[68:71],h[72:75],h[76:79]; r.opaque,r.fill,r.pat,r.style,w=struct.unpack_from('<5H',h,80); r.width=w/100
        r.head=h; r.extra=h[90:]; r.raw=d[o+hd:o+sz]; r.pts,r.rest=points(r.raw); yield r; o+=sz
def load(fn):
    d=open(fn,'rb').read(); assert d[:22]==b'TommySoftware MPG 1.00',fn; return d,list(objects(d,struct.unpack_from('<H',d,0x1c)[0],len(d)))
if __name__=='__main__':
    import sys
    for f in sys.argv[1:]:
        d,obs=load(f); print('==',f.split('/')[-1],len(d),len(obs),'objects')
        for r in obs:
            print(' %s%s w%g st%d f%d p%d o%d %s %s %s'%(KIND.get(r.kind,'?%x'%r.kind),'' if not any(r.pre+r.mid) else ' pre '+r.pre.hex()+' mid '+r.mid.hex(),r.width,r.style,r.fill,r.pat,r.opaque,r.line.hex(),r.fg.hex(),r.bg.hex()), ' '.join(('%x[%g,%g]' if t&0x10 else '%x(%g,%g)')%(t,round(x,3),round(y,3)) for t,x,y in r.pts), ('EXTRA '+r.extra.hex()) if r.extra else '', ('REST %d '%len(r.rest)+r.rest[:60].hex()) if r.rest else '')
