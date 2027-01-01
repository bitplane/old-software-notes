# cadread.py [-v] FILE.cad ..  : reads CadStd drawings (file versions 5 and 6). Lengths are printed in mm.
# Layout: ../format.md (7BC bytes of header, then 11-byte records). -v also prints every object.
import sys,struct
KIND={5:'arrow',6:'arc',7:'polyline',8:'dimension',9:'text',0x13:'circle',0x15:'spline',0x17:'radius-dim',0x19:'angle-dim'}
UNITS=['feet+inches','inches','mm','cm','m','km','inches (fractions)','feet (decimal)']
PAPER={1:'A',2:'B',3:'C',4:'D',5:'E',6:'A4',7:'A3',8:'A2',9:'A1',10:'A0',11:'custom'}   # B C D A2 A1 are guesses
MM=0.00254                                   # the file's unit, 0.0001 inch
def header(b):
    i=lambda o,f='<i': struct.unpack_from(f,b,o)[0]
    return dict(version=b[7],units=UNITS[b[0x5f9]] if b[0x5f9]<8 else b[0x5f9],paper=PAPER.get(b[0x604],b[0x604]),
        portrait=b[0x60e]==90,scale=i(0x5fc,'<d'),sheet=[i(0x5e8+4*k)*MM for k in range(4)],
        accuracy=b[0x5fa],dim_text=b[0x605],dim_arrow=b[0x632],leader_arrow=b[0x633],slant=b[0x5f8],slashed_zero=b[0x60f],
        acc_radial=b[0x65c],acc_angle=b[0x65d],angles_decimal=b[0x65e],line_type=b[0x1c],text_size=b[0x1d],layer=b[0x5d4],
        hidden=[n for n in range(32) if not b[0x634+n//8]>>(n%8)&1],
        type_width=[i(0x164+36*k+4)*MM for k in range(11)])
def read(f):
    b=open(f,'rb').read()
    assert b[:7]==b'CADSTD\x1a' and (len(b)-0x7bc)%11==0,'not a CadStd drawing: %s'%f
    h=header(b); objs=[]; pts=[]; ang=[]; rad=[]; txt=b''
    for k in range(0x7bc,len(b),11):         # the record at 7B1 is never part of the drawing
        r=b[k:k+11]; t=r[1]
        if t==1: x,y=struct.unpack_from('<ii',r,3); pts.append((x*MM,y*MM))
        elif t==2: ang.append(struct.unpack_from('<d',r,3)[0])
        elif t==3: rad.append(struct.unpack_from('<d',r,3)[0]*MM)
        elif t==4: txt+=r[3:3+r[2]]
        else:
            if pts:                          # some samples have an end record with no points: skipped
                o=dict(kind=KIND.get(t,'?%02x'%t),points=pts,style=r[4],layer=r[5],undo=struct.unpack_from('<H',r,7)[0])
                if rad: o['radius']=rad[0]
                if ang: o['angles']=ang
                if t==9: o['text']=txt.decode('cp1252','replace'); o['size']=r[4]
                elif t!=8:
                    # bytes 9-10 are the real width only for line type 11; else take the header's table
                    o['width']=(struct.unpack_from('<H',r,9)[0]*MM if r[4]==11 else h['type_width'][r[4]-1] if 1<=r[4]<=10 else None)
                objs.append(o)
            pts=[]; ang=[]; rad=[]; txt=b''
    return h,objs
def show(o):
    s=f"{o['kind']:10} type {o['style']} layer {o['layer']}  "+' '.join('%.3f,%.3f'%p for p in o['points'][:8])+(' .. %d points'%len(o['points']) if len(o['points'])>8 else '')
    if 'radius' in o: s+=' r=%.3f'%o['radius']
    if 'angles' in o: s+=' angles '+' '.join('%.3f'%a for a in o['angles'])
    if 'text' in o: s+=' %r'%o['text']
    return s
if __name__=='__main__':
    v='-v' in sys.argv
    for f in [a for a in sys.argv[1:] if a!='-v']:
        h,o=read(f); c={}
        for x in o: c[x['kind']]=c.get(x['kind'],0)+1
        print(f"{f}: version {h['version']}, {h['units']}, paper {h['paper']}, {len(o)} objects {c}")
        if v:
            for x in o: print('   ',show(x))
