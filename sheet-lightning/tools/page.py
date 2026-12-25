#!/usr/bin/env python3
"""page.py PATTERN.HGL OUT.svg|OUT.png [WIDTH HEIGHT] - a page in full size from the HP-GL of a pattern: 40 steps are 1 mm, A4 unless told otherwise.
Print the SVG at 100% and check the ruler of 100 mm at the bottom."""
import re,sys
def strokes(path):
    out=[]; down=False; at=(0,0)
    for c in open(path).read().replace('\n','').split(';'):
        k,v=c[:2],[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',c[2:])]
        if k in('PU','PD'): down=k=='PD'
        if k in('PA','PU','PD'):
            for p in zip(v[::2],v[1::2]):
                p=(p[0]/40,p[1]/40)
                if down and p!=at: out[-1].append(p) if out and out[-1][-1]==at else out.append([at,p])
                at=p
    return out
if __name__=='__main__':
    q=strokes(sys.argv[1]); W,H=map(float,sys.argv[3:5]) if len(sys.argv)>4 else (210,297)
    x0=min(x for s in q for x,y in s); x1=max(x for s in q for x,y in s); y1=max(y for s in q for x,y in s); y0=min(y for s in q for x,y in s)
    print(f'{len(q)} strokes, {x1-x0:.2f} x {y1-y0:.2f} mm'); ox,oy=(W-x1+x0)/2-x0,15+y1; q=[[(x+ox,oy-y) for x,y in s] for s in q]
    if x1-x0>W-6 or y1-y0>H-30: sys.exit('does not fit on the page')
    R=[[(W/2-50,H-12),(W/2+50,H-12)]]+[[(W/2-50+i*10,H-12),(W/2-50+i*10,H-(16 if i%5==0 else 14))] for i in range(11)]
    if sys.argv[2].endswith('.svg'):
        open(sys.argv[2],'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}"><g fill="none" stroke="black" stroke-width="0.2">'+''.join('<polyline points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in s)+'"/>' for s in q+R)+'</g></svg>\n')
    else:
        from PIL import Image,ImageDraw
        k=12; im=Image.new('L',(int(W*k),int(H*k)),255); g=ImageDraw.Draw(im)
        for s in q+R: g.line([(x*k,y*k) for x,y in s],fill=0,width=5)
        im.resize((int(W*4),int(H*4)),Image.LANCZOS).save(sys.argv[2])
