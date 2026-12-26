#!/usr/bin/env python3
"""st_cad_kidron.py [-r] FILE.CAD... - reads drawings of ST CAD 1.2 by Yaron Kidron (Atari ST), to the last byte, and lists them.
-p FOLDER  also writes a picture of each, 640 by 400 dots (needs Pillow)
-r         sizes of round shapes as the program shows them after Redraw or Load, not as they were drawn; points aren't shown then
Anything unknown is reported."""
import sys
KINDS=dict(L='line',K='line going on from the last one',F='frame',C='circle',O='oval',A='arc',P='point',X='text')
class Bad(Exception): pass
def number(b,where):
    try: n=int(b.decode('ascii'))
    except ValueError: raise Bad(f'{where}: not a number: {b!r}')
    if str(n).encode()!=b: raise Bad(f'{where}: number written in an unusual way: {b!r}')
    if not -32768<=n<=32767: raise Bad(f'{where}: number too large: {n}')
    return n
def read(data):
    "list of (key, x1, y1, text, x2, y2, last), key '' for an empty record; last is set on the last record, which isn't part of the drawing"
    lines=data.split(b'\r\n')
    if lines.pop()!=b'': raise Bad('the last line has no end')
    if not lines or len(lines)%6: raise Bad(f'{len(lines)} lines, not a multiple of 6')
    out=[]
    for i in range(0,len(lines),6):
        k,x1,y1,t,x2,y2=lines[i:i+6]; w=f'record {i//6+1}'
        if k!=b'\0' and k.decode('latin1') not in KINDS: raise Bad(f'{w}: unknown kind {k!r}')
        if len(t)>10: raise Bad(f'{w}: text of {len(t)} characters')
        out.append(('' if k==b'\0' else k.decode(),number(x1,w),number(y1,w),t.decode('cp437'),number(x2,w),number(y2,w),i+6==len(lines)))
    return out
def radii(r,redraw):
    k,x,y,t,a,b,_=r
    if redraw: a,b=abs(a-x),abs(b-y)
    return (a,a) if k=='C' else (a,b)
def say(r,redraw):
    k,x,y,t,a,b,last=r
    if not k: s='empty'
    elif k in 'LF': s=f'{KINDS[k]} {x},{y} to {a},{b}'
    elif k=='K': s=f'{KINDS[k]} {a},{b} to {x},{y}'
    elif k=='P': s=f'point {x},{y}'
    elif k=='X': s=f'text {t!r} at {x},{y}'
    else: s='%s, middle %d,%d, radius %d'%(KINDS[k],x,y,radii(r,redraw)[0])+('' if k=='C' else ' across and %d up'%radii(r,redraw)[1])
    return s+(', left over, not part of the drawing' if last and k else '')
def draw(records,redraw):
    from PIL import Image,ImageDraw
    im=Image.new('L',(640,400),255); d=ImageDraw.Draw(im)
    for r in records:
        k,x,y,t,a,b,_=r
        if k in('L','K'): d.line((x,y,a,b),0)
        elif k=='F': d.rectangle((min(x,a),min(y,b),max(x,a),max(y,b)),None,0)
        elif k=='P' and not redraw: d.point((x,y),0)
        elif k and k in 'COA':
            u,v=radii(r,redraw); box=(x-u,y-v,x+u,y+v)
            d.arc(box,180,360,0) if k=='A' else d.ellipse(box,None,0)
        elif k=='X': d.text((x,y-9),t,0)
    return im
if __name__=='__main__':
    a=sys.argv[1:]; redraw='-r' in a; a=[q for q in a if q!='-r']; folder=None
    if a[:1]==['-p']: folder=a[1]; a=a[2:]
    if not a: sys.exit(__doc__)
    bad=0
    for n in a:
        try: R=read(open(n,'rb').read())
        except Bad as e: print(f'{n}: {e}'); bad=1; continue
        print(f'{n}: {len(R)-1} objects'); print(*('  '+say(r,redraw) for r in R),sep='\n')
        if folder: draw(R,redraw).save(f"{folder}/{n.split('/')[-1].rsplit('.',1)[0]}.png")
    sys.exit(bad)
