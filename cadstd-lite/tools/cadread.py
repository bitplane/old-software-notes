# cadread.py FILE.. : reads CadStd .cad files, prints a summary, and with -svg OUT draws one
import sys,struct,math
LAYER=['#000','#cc0','#0cc','#0c0','#808080','#00f','#f0f','#f00','#fd0','#fa0','#088','#080','#c0c0c0','#008','#808','#a0522d']
KIND={5:'arrow',6:'arc',7:'polyline',8:'dimension',9:'text',0x13:'circle',0x15:'spline'}
def read(f):
    b=open(f,'rb').read(); assert b[:7]==b'CADSTD\x1a'; i=0x7bc; o=[]; d=[]      # the record at 7B1 is never part of the drawing
    assert (len(b)-i)%11==0,(f,len(b)-i)
    for k in range(i,len(b),11):
        r=b[k:k+11]; t=r[1]
        if t==1: d.append(('p',)+struct.unpack('<ii',r[3:]))
        elif t==2: d.append(('a',)+struct.unpack('<d',r[3:]))
        elif t==3: d.append(('r',)+struct.unpack('<d',r[3:]))
        elif t==4: d.append(('t',r[3:3+r[2]].decode('cp1252','replace')))
        else: o.append((KIND.get(t,'?%02x'%t),d,dict(style=r[4],layer=r[5],b6=r[6],undo=struct.unpack('<H',r[7:9])[0],width=struct.unpack('<H',r[9:])[0]))); d=[]
    return b[:i],o,d
if __name__=='__main__':
    for f in sys.argv[1:]:
        h,o,rest=read(f); print(f'== {f} v{h[7]} header {len(h)}, {len(o)} objects, left over {len(rest)}'); c={}
        for k,d,e in o: s=(k,''.join(x[0] for x in d) if len(d)<9 else 'p..'); c[s]=c.get(s,0)+1
        print('  ',c, 'layers',sorted({e['layer'] for _,_,e in o}),'styles',sorted({(k[:3],e['style']) for k,_,e in o}),'b6',{e['b6'] for _,_,e in o})
