#!/usr/bin/env python3
"""ocd.py FILE... - list everything in an OCAD 6 map (.ocd), by the maker's description of the format. -s: no symbols, -b: every spare byte that isn't 0"""
import sys, struct
from struct import unpack_from as U
def ps(d,o,n): return d[o+1:o+1+min(d[o],n)].decode('cp1252','replace')
def pt(d,o):
    x,y=U('<ii',d,o); m=''
    if x&1: m+='c'      # first curve handle
    if x&2: m+='d'      # second curve handle
    if x&4: m+='L'      # no left line from here
    if y&1: m+='k'      # corner
    if y&2: m+='h'      # first point of a hole
    if y&4: m+='R'      # no right line from here
    if y&8: m+='D'      # dash point
    if x&0xf8 or y&0xf0: m+='?%x,%x'%(x&255,y&255)
    return '%.2f,%.2f%s'%((x>>8)/100,(y>>8)/100,m)
def elts(d,o,n):
    e=o+8*n; r=[]
    while o<e:
        t,f,c,w,di,np,r1,r2=U('<hHhhhhhh',d,o); o+=16
        r.append('    part %s flags %d colour %d width %.2f diameter %.2f%s: %s'%({1:'line',2:'area',3:'circle',4:'dot'}.get(t,t),f,c,w/100,di/100,' RES %d %d'%(r1,r2) if r1 or r2 else '',' '.join(pt(d,o+8*i) for i in range(np)))); o+=8*np
    if o!=e: r.append('    PARTS END WRONG %d'%(o-e))
    return r
def sym(d,o,out):
    size,num,otp,tp,fl,ext,sel,st,r2,r3,fp=U('<hhhBBhBBhhi',d,o)
    cols=[i for i in range(256) if d[o+20+i//8]>>(i%8)&1]
    kind={1:'point',2:'line',3:'area',4:'text',5:'rectangle'}.get(otp,otp)
    if otp==2 and tp==1: kind='line text'
    out.append('symbol %.1f %s "%s" size %d extent %.2f selected %d status %d colours %s%s'%(num/10,kind,ps(d,o+52,31),size,ext/100,sel,st,cols,' RES %d %d flags %d'%(r2,r3,fl) if r2 or r3 or fl else ''))
    p=o+348; end=p; h=lambda *q:tuple(q)
    if otp==1:
        n,r=U('<hh',d,p); out+=elts(d,p+4,n); end=p+4+8*n
    elif otp==2 and tp==0:
        v=U('<38h',d,p); 
        names='colour width ends fromstart toend mainlen endlen maingap secgap endgap minsym nprim primdist dblmode dblflags fillcol leftcol rightcol dblwidth leftw rightw dbllen dblgap res res res decmode declast decres frcol frw frstyle prim sec corner start end res'.split()
        out.append('    '+' '.join('%s=%d'%(a,b) for a,b in zip(names,v) if b)); q=p+76
        for nm,n in zip(('main','second','corner','start','end'),v[32:37]):
            if n: out.append('   %s symbol'%nm); out+=elts(d,q,n); q+=8*n
        end=q
    elif otp==3:
        v=U('<16h',d,p); names='flags fill fillcol hatch hcol hwidth hdist hang1 hang2 res struct swidth sheight sangle res data'.split()
        out.append('    '+' '.join('%s=%d'%(a,b) for a,b in zip(names,v) if b)); out+=elts(d,p+32,v[15]); end=p+32+8*v[15]
    elif otp in(2,4):
        f=ps(d,p,31); c,s,w,it,cs,chs,ws,al=U('<hhhBBhhh',d,p+32); q=p+46
        t='    font "%s" colour %d size %.1f weight %d italic %d charset %d charspace %d wordspace %d align %d'%(f,c,s/10,w,it,cs,chs,ws,al)
        if otp==4:
            a=U('<hhhhh',d,q); tabs=U('<32i',d,q+10); lb=U('<5h',d,q+138); q+=148
            t+=' linespace %d paraspace %d indents %d %d tabs %s linebelow %s'%(a[0],a[1],a[2],a[3],tabs[:a[4]],lb)
        fm,=U('<h',d,q); g=U('<6h',d,q+34); t+=' second %d "%s" colour %d size %.1f weight %d italic %d offset %d %d'%(fm,ps(d,q+2,31),g[0],g[1]/10,*g[2:]); end=q+46
        out.append(t)
    elif otp==5:
        a=U('<hhhHhhhhh',d,p); t=ps(d,p+18,3); r,=U('<h',d,p+22); fo=ps(d,p+24,31); g=U('<6h',d,p+56); end=p+68
        out.append('    colour %d width %.2f radius %.2f grid %d cell %.2f x %.2f gridcol %d gridw %d unnumbered %d "%s" res %d font "%s" %s'%(a[0],a[1]/100,a[2]/100,a[3],a[4]/100,a[5]/100,a[6],a[7],a[8],t,r,fo,g))
    if end-o!=size: out.append('    SIZE DIFFERS: read %d, size %d'%(end-o,size))
def dump(d,symbols=True):
    out=[]; mk,sec,ver,sub,fs,fi,sp,ss,ip,isz,r1,r2,r3,r4=U('<hhhhiiiiiiiiii',d,0)
    out.append('mark %x section %d version %d.%d symbols@%d index@%d setup@%d+%d info@%d+%d res %s length %d'%(mk&0xffff,sec,ver,sub,fs,fi,sp,ss,ip,isz,(r1,r2,r3,r4),len(d)))
    out.append('info: %r'%d[ip:ip+isz].split(b'\0')[0].decode('cp1252'))
    nc,ns=U('<hh',d,48); out.append('colours %d separations %d cmyk screens %s'%(nc,ns,U('<10h',d,52)))
    for i in range(nc):
        o=72+72*i; n,r=U('<hh',d,o); out.append('  colour row %d: number %d "%s" cmyk %s%s seps %s'%(i,n,ps(d,o+8,31),'/'.join('%g'%(b/2) for b in d[o+4:o+8]),' RES %d'%r if r else '',list(d[o+40:o+40+ns])))
    for i in range(ns):
        o=18504+24*i; out.append('  separation %d "%s" cmyk %s freq %g angle %g'%(i,ps(d,o,15),list(d[o+16:o+20]),U('<h',d,o+20)[0]/10,U('<h',d,o+22)[0]/10))
    b=fs
    while b and symbols:
        nx,=U('<i',d,b)
        for i in range(256):
            o,=U('<i',d,b+4+4*i)
            if o: sym(d,o,out)
        b=nx
    have=set()
    h=fs
    while h:
        for i in range(256):
            so,=U('<i',d,h+4+4*i)
            if so: have.add(U('<h',d,so+2)[0])
        h,=U('<i',d,h)
    b=fi; k=0
    while b:
        nx,=U('<i',d,b)
        for i in range(256):
            e=b+4+24*i; x0,y0,x1,y1,o,ln,s=U('<iiiiiHh',d,e)
            if ln==0 and s==0 and o==0: continue
            k+=1
            if s==0: out.append('object %d deleted @%d len %d'%(k,o,ln)); continue
            sy,ot,uc,ni,nt,an,rr=U('<hBBhhhh',d,o); rest=d[o+12:o+32]
            if sy!=-1 and sy not in have: out.append('object %d: symbol %.1f is not in the file'%(k,sy/10))
            t=d[o+32+8*ni:o+32+8*(ni+nt)].split(b'\0')[0]
            t=(' text %r'%t.decode('cp1252')) if nt else ''
            out.append('object %d symbol %.1f kind %d angle %g box %.2f,%.2f..%.2f,%.2f len %d%s%s%s: %s'%(k,sy/10,ot,an/10,(x0>>8)/100,(y0>>8)/100,(x1>>8)/100,(y1>>8)/100,ln,'' if ln==32+8*(ni+nt) else '(!%d)'%(32+8*(ni+nt)),t,' RES %d %s'%(rr,rest.hex()) if rr or any(rest) else '',' '.join(pt(d,o+32+8*i) for i in range(ni))))
        b=nx
    # settings
    s=d[sp:sp+ss]+bytes(3000); g=U('<iidhhhhddddddd',s[:4096]) if 0 else None
    o=0; r=[]
    def f(n,fmt):
        nonlocal o
        v=U('<'+fmt,s,o); o+=struct.calcsize('<'+fmt); r.append('%s=%s'%(n,v[0] if len(v)==1 else v)); return v
    f('screen centre','ii'); r[-1]='screen centre='+pt(s,0)
    for n,m in (('paper grid','d'),('workmode','h'),('linemode','h'),('editmode','h'),('symbol','h'),('scale','d'),('realx','d'),('realy','d'),('realangle','d'),('realgrid','d'),('gpsangle','d')): f(n,m)
    o+=12*40; f('ngps','i'); f('draftx','d'); f('drafty','d'); o+=8; r.append('template="%s"'%ps(s,o,255)); o+=256; f('template on','h'); f('template dpi','h'); f('template angle','d'); o+=16
    r.append('print window=%s..%s'%(pt(s,o),pt(s,o+8))); o+=16
    f('print grid','h'); f('print grid colour','h'); f('overlap','hh'); f('print scale','d'); f('intensity','h'); f('linewidth','h'); o+=2; f('stdfonts','h'); o+=4; r.append('partial=%s..%s'%(pt(s,o),pt(s,o+8))); o+=16; f('zoom','d'); o+=9*16; f('nzoomhist','i')
    out.append('settings (%d read of %d): '%(o,ss)+', '.join(r))
    return out
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x!='-s']
    for fn in a:
        print('##',fn); print('\n'.join(dump(open(fn,'rb').read(),'-s' not in sys.argv)))
