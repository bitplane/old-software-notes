#!/usr/bin/env python3
"""What is understood of a Richpeace V8 .dgs file (and the magic of .mkr).  dgsread.py FILE
Strings are MFC CString: length byte (0xff: u16 follows), GBK text. Numbers are int32, cm*1000, x right, y down."""
import struct,sys,re

def cstr(d,o):
    n=d[o]; o+=1
    if n==0xff: n=struct.unpack_from('<H',d,o)[0]; o+=2
    return d[o:o+n].decode('gbk','replace'),o+n
u32=lambda d,o:struct.unpack_from('<I',d,o)[0]
i32=lambda d,o:struct.unpack_from('<i',d,o)[0]

def style(d):
    o=0x10; out=[]
    for _ in range(5): s,o=cstr(d,o); out.append(s)
    return dict(zip(('?','order','name','customer','note'),out))

def sizes(d):
    """size table: u32 n; n * (CString name, COLORREF, u8 shown, 8 bytes); u32 base index; ea 91 54 a9;
    u32 nmeasure; nmeasure * (CString name, n int32 values, int32 0)"""
    for m in re.finditer(re.escape(bytes.fromhex('ea9154a9')),d):
        for s in range(m.start()-8,max(0x10,m.start()-900),-1):
            n=u32(d,s)
            if not 1<=n<=40: continue
            try:
                o=s+4; lst=[]
                for _ in range(n):
                    name,o=cstr(d,o); col=d[o:o+3].hex(); shown=d[o+4]
                    if d[o+3] or shown>1 or not name or min(name)<' ': raise ValueError
                    o+=13; lst.append((name,col,bool(shown)))
                if o+4!=m.start() or u32(d,o)>=n: raise ValueError
            except (ValueError,IndexError): continue
            base=u32(d,o); o=m.end(); k=u32(d,o); o+=4; meas=[]
            for _ in range(k):
                name,o=cstr(d,o); meas.append((name,[i32(d,o+4*j)/1000 for j in range(n)])); o+=4*n
            return lst,base,meas
    return None

def font(d,o):
    """LOGFONT: 5 int32 (height, width, escapement, orientation, weight), 8 bytes, CString face"""
    h,w,esc,ori,wt=struct.unpack_from('<5i',d,o); b=d[o+20:o+28]; face,e=cstr(d,o+28)
    return dict(height_cm=abs(h)/1000,angle=esc/10,weight=wt,italic=b[0],underline=b[1],charset=b[3],face=face),e

def texts(d):
    out=[]
    for m in re.finditer(rb'(?s)[\x90\xbc]\x01\x00\x00[\x00\x01\xff]{3}',d):
        f=m.start()-16                    # the weight field
        if i32(d,f)>=0: continue          # stored text has a negative height
        for s in range(f-1,max(0,f-700),-1):
            n=d[s]
            if n<0xff and s+1+n==f and n: pass
            elif n==0xff and s+3+struct.unpack_from('<H',d,s+1)[0]==f: pass
            else: continue
            t,_=cstr(d,s)
            if '\x00' in t or u32(d,s-12)!=1 or u32(d,s-16)!=0: continue
            fn,_=font(d,f); out.append(dict(x=i32(d,s-8)/1000,y=i32(d,s-4)/1000,text=t,**fn)); break
    return out

def pieces(d):
    """after a5 5a 5a a5: u32 number of pieces, then the first piece's CString name, comment, code"""
    a=d.find(bytes.fromhex('a55a5aa5'))
    if a<0 or not u32(d,a+4) or u32(d,a+4)>1000: return None
    o=a+8; name,o=cstr(d,o); com,o=cstr(d,o); code,o=cstr(d,o)
    return dict(count=u32(d,a+4),name=name,comment=com,code=code)

def points(d):
    out=[]
    for o in range(0x20,len(d)-20):
        x,y,a,b,c=struct.unpack_from('<iiiii',d,o)
        if a==0 and b==0 and c in (1,2,3) and 100<abs(x)<10**7 and 100<abs(y)<10**7 and x!=65536:
            out.append((o,x/1000,y/1000))
    return out

if __name__=='__main__':
    d=open(sys.argv[1],'rb').read()
    if d[:4]==b'RPMF': sys.exit('RPMF marker file; embedded pattern data at '+hex(d.find(b'EGPRp')))
    if d[:5]!=b'EGPRp': sys.exit('not a Richpeace file known here')
    print('bytes',len(d))
    st=style(d)
    if any(st.values()): print('style',st)
    s=sizes(d)
    if s: print('sizes',s[0],'base',s[1]); s[2] and print('measures',s[2])
    for t in texts(d): print('text',t)
    p=pieces(d)
    if p: print('pieces',p)
    for o,x,y in points(d): print(f'{o:#06x} point x={x:g} y={y:g} cm')
