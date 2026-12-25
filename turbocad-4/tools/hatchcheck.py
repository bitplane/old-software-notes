"""hatchcheck.py FILE.dxf ANGLE SPACING - where the lines of a hatch lie, across their direction, as a remainder of the spacing"""
import subprocess,sys,os,re,math
t=subprocess.run([sys.executable,'-I',os.path.dirname(os.path.realpath(__file__))+'/dxfpts.py',sys.argv[1]],capture_output=True,text=True).stdout
a=math.radians(float(sys.argv[2])); s=float(sys.argv[3]); r=[]
for m in re.finditer(r'^LINE.*? 10=(\S+) 20=(\S+) 11=(\S+) 21=(\S+)',t,re.M):
    x,y,X,Y=map(float,m.groups()); g=math.degrees(math.atan2(Y-y,X-x))
    r.append((round(g,3),round((-x*math.sin(a)+y*math.cos(a))%s,5)))
print(sys.argv[1],len(r),sorted(set(r))[:6])
