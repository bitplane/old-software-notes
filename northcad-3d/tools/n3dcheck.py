# n3dcheck.py FILE.N3D SCREEN.png - draws a saved drawing with the view in the file, and counts how many of its line pixels are in a picture of the 640x480 screen
import sys,math,numpy as np; from PIL import Image,ImageDraw
sys.path.insert(0,sys.path[0] or '.'); from n3dlist import load
d=load(sys.argv[1]); im=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(int); rot,tip=(math.radians(v) for v in d['h3'][2:4]); x0,y0,x1,y1=d['win']
def scr(p):
    x,z,y=p[0],p[1],-p[2]; h=x*math.cos(rot)+y*math.sin(rot); deep=y*math.cos(rot)-x*math.sin(rot); v=z*math.cos(tip)+deep*math.sin(tip)
    return 274-KX/2+(h-x0)/(x1-x0)*KX, 249.5-(v-(y0+y1)/2)/(x1-x0)*KY
best=(0,)
for KX in range(541,549):
    for KY in range(520,531):
        hit=tot=0
        for a,b,*_ in d['lines']:
            p,q=scr(d['points'][a-1]),scr(d['points'][b-1])
            for t in np.linspace(.03,.97,25):
                x,y=p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t; i,j=round(y),round(x)
                if 24<=i<478 and 6<=j<546: tot+=1; hit+=bool((im[i-1:i+2,j-1:j+2].sum(2)>0).any())
        best=max(best,(hit/tot,KX,KY,tot))
print(best)
