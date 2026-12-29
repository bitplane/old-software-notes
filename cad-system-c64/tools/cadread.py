#!/usr/bin/env python3
"""Reader for the files of The CAD System V3.0D (C64).  cadread.py [-o DIR] FILE... -> PNG
Files are told apart by content. Input: the bytes as on the C64 disk (PRG with its 2-byte load address, or SEQ)."""
import sys, os

def bitmap(b):
    """8000 bytes of C64 hires bitmap (40x25 cells of 8 rows) -> 200 rows of 320 pixels (0/1)"""
    px=[[0]*320 for _ in range(200)]
    for i,v in enumerate(b[:8000]):
        cell,row=divmod(i,8); cy,cx=divmod(cell,40)
        for bit in range(8): px[cy*8+row][cx*8+bit]=(v>>(7-bit))&1
    return px

def unpack_jj(b):
    """compressed Doodle: FE value count (count 0 = 256); everything else is itself"""
    o=bytearray(); i=0
    while i<len(b):
        if b[i]==0xFE and i+2<len(b): o+=bytes([b[i+1]])*(b[i+2] or 256); i+=3
        else: o.append(b[i]); i+=1
    return bytes(o)

def rle(d):
    """CompuServe RLE, ESC G H = 256x192: alternating runs (lit first), length = byte-32, ends with ESC"""
    w,h={b'H':(256,192),b'M':(128,96)}[d[2:3]]
    flat=[]; bit=1          # the first run of the file is lit pixels
    for c in d[3:]:
        if c==27: break
        if c<32: continue
        flat+=[bit]*(c-32); bit^=1
    flat=(flat+[0]*(w*h))[:w*h]
    return [flat[y*w:(y+1)*w] for y in range(h)]

def figure(b):
    """figure: pairs (x, y) of dot offsets from the cursor, sign-and-magnitude bytes ($85 = -5), ended by FF FF"""
    pts=[]
    for i in range(0,len(b)-1,2):
        if b[i]==0xFF and b[i+1]==0xFF: break
        pts.append(tuple(-(v&127) if v&128 else v for v in (b[i],b[i+1])))
    return pts

def read(d):
    if d[:2]==b'\x1bG': return 'rle', rle(d)
    la=d[0]|d[1]<<8; body=d[2:]
    if la==0x6000 and len(body)>=8000: return 'hires', bitmap(body)
    if la==0x5C00:
        if len(body)!=9216: kind,body='compressed doodle',unpack_jj(body)
        else: kind='doodle'
        return kind, bitmap(body[1024:])
    if la==0x9E00:
        pts=figure(body); x0=min(p[0] for p in pts); y0=min(p[1] for p in pts)
        px=[[0]*(max(p[0] for p in pts)-x0+1) for _ in range(max(p[1] for p in pts)-y0+1)]
        for x,y in pts: px[y-y0][x-x0]=1
        print('  offsets from the cursor:',sorted(set(pts))[:6] if len(set(pts))<7 else 'x %d..%d y %d..%d'%(x0,max(p[0] for p in pts),y0,max(p[1] for p in pts)))
        return 'figure', px
    raise ValueError('not a file of this program (load address %04x, %d bytes)'%(la,len(d)))

def save_png(px,path):
    from PIL import Image
    im=Image.new('L',(len(px[0]),len(px)))
    im.putdata([255 if v else 0 for r in px for v in r]); im.save(path)

if __name__=='__main__':
    args=sys.argv[1:]; out='.'
    if '-o' in args: i=args.index('-o'); out=args[i+1]; del args[i:i+2]
    for f in args:
        d=open(f,'rb').read()
        try: kind,px=read(d)
        except (ValueError,KeyError) as e: print(f,'ERROR',e); continue
        save_png(px,os.path.join(out,os.path.basename(f)+'.png'))
        lit=[(x,y) for y,r in enumerate(px) for x,v in enumerate(r) if v]
        box=(min(x for x,y in lit),min(y for x,y in lit),max(x for x,y in lit),max(y for x,y in lit)) if lit else None
        print(os.path.basename(f),kind,len(d),'bytes; %d lit; bbox %s'%(len(lit),box))
