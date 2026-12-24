"""sums.py - our own surveying sums, done without the program, to check it by. Positions are (north, east); a bearing is (code, DD.MMSS): 1 NE, 2 SE, 3 SW, 4 NW"""
import math
def dms(a):
    s=-1 if a<0 else 1; a=round(abs(a)*1e6)/1e6; d=int(a+1e-9); m=int(round((a-d)*1e6)//1e4); x=(round((a-d)*1e6)-m*1e4)/100
    return s*(d+m/60+x/3600)
def todms(x):
    t=round(abs(x)*3600); return f"{'-' if x<0 else ''}{t//3600}.{t//60%60:02}{t%60:02}"
def az(code,a):
    a=dms(a); return {1:a,2:180-a,3:180+a,4:360-a}[code]%360
def brg(z):
    z%=360; q=int(z//90)+1 if z<360 else 1; a={1:z,2:180-z,3:z-180,4:360-z}[q]; return 'NSSN'[q-1]+todms(a)+'EEWW'[q-1]
def go(p,z,d): return p[0]+d*math.cos(math.radians(z)),p[1]+d*math.sin(math.radians(z))
def inv(p,q): dn,de=q[0]-p[0],q[1]-p[1]; return math.degrees(math.atan2(de,dn))%360,math.hypot(dn,de)
def area(P): return abs(sum(P[i][1]*P[(i+1)%len(P)][0]-P[(i+1)%len(P)][1]*P[i][0] for i in range(len(P))))/2
def curve(p,z,delta,r):
    """from BC p on tangent azimuth z, delta degrees (right positive): RP, EC, new azimuth, arc, chord, tangent, external"""
    s=1 if delta>0 else -1; c=go(p,z+90*s,r); e=go(c,z-90*s+delta,r); d=math.radians(abs(delta))
    return c,e,(z+delta)%360,r*d,2*r*math.sin(d/2),r*math.tan(d/2),r/math.cos(d/2)-r
