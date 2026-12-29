# our survey: a knoll behind the barn, a dry gully between them.  feet.
import math,random
random.seed(11)
def z(x,y):
    base=100+0.012*x+0.008*y
    knoll=34*math.exp(-(((x-430)/135)**2+((y-270)/115)**2))
    spur=9*math.exp(-(((x-300)/110)**2+((y-320)/80)**2))
    gully=-7*math.exp(-(((x-230-0.18*(y-200))/32)**2))
    return base+knoll+spur+gully
pts=[]
for j in range(9):
    for i in range(13):
        x=i*50; y=j*50
        if 0<i<12 and 0<j<8: x+=random.randint(-11,11); y+=random.randint(-11,11)
        pts.append((x,y,round(z(x,y),1)))
open('HILL.XYZ','w',newline='\r\n').write(''.join(f'{x} {y} {h}\n' for x,y,h in pts))
def gx(y): return 230+0.18*(y-200)
br=[(round(gx(y)),y,round(z(gx(y),y),1)) for y in range(0,401,40)]
open('GULLY.TXT','w',newline='\r\n').write('COLOR = 255, 0, 0\nNVETRS = %d\n'%len(br)+''.join(f'{a:.1f} {b:.1f} {c:.1f}\n' for a,b,c in br))
print(len(pts),min(p[2] for p in pts),max(p[2] for p in pts))
