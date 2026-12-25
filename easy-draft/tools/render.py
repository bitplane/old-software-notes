#!/usr/bin/env python3
"""render.py FILE OUT.png [SCREEN.png] - draws an Easy Draft drawing from its file alone, 16 dots to a foot of a 40 ft screen; with a third picture: the program's own screen for comparison, theirs in red, ours in green, both white"""
import sys,math,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dump import read,decode,encode
from PIL import Image,ImageDraw,ImageChops
EGA=['#000','#00a','#0a0','#0aa','#a00','#a0a','#a50','#aaa','#555','#55f','#5f5','#5ff','#f55','#f5f','#ff5','#fff']
WIDE={8:0,9:4.5,10:6.5,11:1.5,12:3.5}      # inches between the two lines
def draw(path,mono=False):
    h,I=read(path); im=Image.new('RGB',(640,480)); g=ImageDraw.Draw(im); foot=1 if h['unit']=='FT.' else 12; k=640/(h['across'] or 10)
    O=h['objects']; x0,y0=(O[0][0],O[0][1]) if O else (300,200); x,y=x0,y0; main=None; n=0; hidden=False; ink=1; arc=None
    for a,l,c,t in I:
        c=int(c); t=int(t); dx,dy=(q*k for q in decode(a,l)); col='#fff' if mono else EGA[c if c<16 else c-15]
        if t==0 and n: # next object in the list
            main=(x,y); ox,oy=O[n][0]-x0,O[n][1]-y0; far=encode(ox,oy)[1]; s=O[n][3]*k/far if far else 0; x,y=x0+ox*s,y0+oy*s; hidden=O[n][2]==1
        if t==0: n+=1
        if hidden and t!=6: x+=dx; y+=dy; continue
        if t==6: x,y=main; hidden=False; x+=dx; y+=dy; continue
        if t==2 and c: r=l*k; g.ellipse((x-r,y-r,x+r,y+r),outline=col)
        if t==3: arc=(x,y,l*k,math.degrees(math.atan2(dy,dx)))
        if t==4 and arc: X,Y,r,b=arc; g.arc((X-r,Y-r,X+r,Y+r),math.degrees(math.atan2(dy,dx)),b,fill=col); arc=None
        if t==7 and not mono:
            p=(round(x+dx),round(y+dy))
            if 0<=p[0]<640 and 0<=p[1]<480: ImageDraw.floodfill(im,p,Image.new('RGB',(1,1),col).getpixel((0,0)),border=Image.new('RGB',(1,1),EGA[ink]).getpixel((0,0)))
        if t in(0,1) and c: g.line((x,y,x+dx,y+dy),fill=col)
        if t in WIDE and c:
            w=WIDE[t]/12*foot*k; L=math.hypot(dx,dy) or 1; u,v=-dy/L*w,dx/L*w; g.line((x,y,x+dx,y+dy,x+dx+u,y+dy+v,x+u,y+v,x,y),fill=col)
        if t not in(7,) and c: ink=c if c<16 else c-15
        x+=dx; y+=dy
    return im
if __name__=='__main__':
    if len(sys.argv)>3:
        a=draw(sys.argv[1],True).convert('L').point(lambda v:255*(v>0)); b=Image.open(sys.argv[3]).convert('L').crop((0,0,640,480)).point(lambda v:255*(v>0)); Image.merge('RGB',(b,a,ImageChops.darker(a,b))).save(sys.argv[2])
    else: draw(sys.argv[1]).save(sys.argv[2])
