# our own terrain: a XYZ point cloud (Semis XYZ import format: number x. y. z.) covering the test axis
import math,sys
n=0
with open(sys.argv[1],'w',newline='\r\n') as f:
    for y in range(0,801,40):
        for x in range(0,1001,40):
            n+=1
            z=100+0.012*x+0.006*y+3*math.sin(x/140)*math.cos(y/170)
            f.write(f"{n} {x:.3f} {y:.3f} {z:.3f}\n")
