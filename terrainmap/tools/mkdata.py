import math,random,sys
o=sys.argv[1]
def w(n,lines): open(f'{o}/{n}','w',newline='\r\n').write(''.join(l+'\n' for l in lines))
base=[(0,0,100),(100,0,100),(100,100,100),(0,100,100)]
for h in (150,160): w(f'PYR{h}.XYZ',['%f %f %f'%p for p in base+[(50,50,h)]])
random.seed(7); pts=[]
for j in range(9):
    for i in range(9):
        x=i*100+(random.uniform(-25,25) if 0<i<8 else 0); y=j*100+(random.uniform(-25,25) if 0<j<8 else 0)
        z=100+60*math.exp(-((x-300)**2+(y-450)**2)/45000)+35*math.exp(-((x-600)**2+(y-250)**2)/20000)+x/80
        pts.append((x,y,z))
w('HILL81.XYZ',['%f %f %f'%p for p in pts])
c=[]
for z,r in ((10,90),(20,60),(30,30)):
    ring=[(100+r*math.cos(math.radians(a)),100+r*math.sin(math.radians(a))) for a in range(0,361,45)]
    c+=['ELEV = %f'%z,'NVERTS = %d'%len(ring)]+['%f,%f'%p for p in ring]
w('CONT3.TXT',c)
g=['OriginX = 0.000000','OriginY = 0.000000','OriginZ = 101.000000','NROWS = 4','NCOLS = 5','GridWidth = 25.000000','GridHeight = 25.000000']
g+=[''.join('%12.4f'%(100+10*r+k) for k in range(1,6)) for r in range(4)]
w('GRID54.TXT',g)
w('SQUARE.XYZ',['%f %f %f'%p for p in base])
w('BRK1.TXT',['COLOR = 255, 0, 0','NVETRS = 3','10.000000 50.000000 130.000000','50.000000 50.000000 130.000000','90.000000 50.000000 130.000000'])
