"""sums.py - the sizes of the two wheels, how far the drawn tooth is from a true involute, and whether the wheels run when they turn, also with cloth between the rollers. Inches, degrees.
    python3 sums.py [ANGLE LONG DEEP PLAY ROUND]"""
import math,sys
import numpy as np
A,LONG,DEEP,PLAY,K=(float(x) for x in sys.argv[1:6]) if len(sys.argv)>5 else (14.5,.35,.45,.02,.4)      # slope of the tooth, how far it stands out of the middle circle and goes in, what each side is thinner, and the radius of a side as a part of the wheel's
D=math.radians; G=math.degrees; SIZE=4; BIG,SMALL,APART=30,18,6.
def wheel(N):
    R=N/SIZE/2; return dict(N=N,R=R,out=R+LONG,inn=R-DEEP,b=R*math.cos(D(A)),c=R*math.sqrt(1+K*K-2*K*math.sin(D(A))),s=R*K,h=90/N-G(PLAY/R))
def half(w,r):
    """half the angle that a tooth of the drawing takes at the distance r: its side is an arc of radius s round a point at the distance c"""
    B=lambda r:np.degrees(np.arccos(np.clip((w['c']**2+r*r-w['s']**2)/(2*w['c']*r),-1,1)))
    return w['h']-B(w['R'])+B(r)
inv=lambda a:math.tan(a)-a
def true(w,r): return w['h']+G(inv(D(A))-inv(math.acos(min(1,w['b']/r))))
def deep(w,x,y,turn):
    """is a point in the wheel? 0 or less is outside; the number is about how far in, along the circle"""
    r=np.hypot(x,y); p=360/w['N']; t=(np.degrees(np.arctan2(y,x))-turn+p/2)%p-p/2
    e=np.where(r<=w['inn'],w['inn']-r+1e-9,np.where(r>w['out'],-1,np.radians(half(w,np.maximum(r,1e-6))-abs(t))*r)); return e
def edge(w,n=60):
    r=np.linspace(w['inn'],w['out'],n); H=half(w,r); tip=np.linspace(-H[-1],H[-1],15)
    a=np.concatenate([-H,H,tip]); q=np.concatenate([r,r,np.full(15,w['out'])]); a=np.concatenate([a+360/w['N']*i for i in range(-5,6)]); return np.tile(q,11),a
def clash(W,V,t,u,d):
    """W at 0,0 turned t, V at d,0 turned u: the deepest that either goes into the other"""
    r,a=edge(W); a=np.radians(a+round(-t/360*W['N'])*360/W['N']+t); x,y=r*np.cos(a),r*np.sin(a); m=deep(V,x-d,y,u).max()
    r,a=edge(V); k=round((180-u)/360*V['N']); a=np.radians(a+k*360/V['N']+u); x,y=d+r*np.cos(a),r*np.sin(a); return max(m,deep(W,x,y,t).max())
def run(W,V,d,steps=40):
    """turn W through one tooth; how far V can turn each way. Returns the smallest play, and how unevenly V follows when it's pushed (inches at its middle circle)"""
    lo=[];hi=[]; p=360/V['N']; got=0.
    for k in range(steps+1):
        t=360/W['N']*k/steps; base=180-p/2-t*W['N']/V['N']      # tooth of W to the right, gap of V to the left
        grid=np.linspace(-p/2,p/2,121); f=np.array([clash(W,V,t,base+g,d)<=1e-4 for g in grid]); 
        if not f.any(): return None
        i=np.nonzero(f)[0][np.argmin(abs(grid[f]-got))]; got=grid[i]; a=i
        while a>0 and f[a-1]: a-=1
        b=i
        while b<120 and f[b+1]: b+=1
        lo.append(grid[a]);hi.append(grid[b])
    lo,hi=np.radians(lo)*V['R'],np.radians(hi)*V['R']; return min(hi-lo),max(hi)-min(hi),max(lo)-min(lo)
if __name__=='__main__':
    W,V=wheel(BIG),wheel(SMALL)
    print(f'{BIG} teeth on a roller {2*W["R"]} across: {BIG/2/W["R"]:g} for each inch. {SMALL/SIZE} x {SIZE} = {SMALL} teeth. {W["R"]}+{V["R"]} = {W["R"]+V["R"]}')
    for w in(W,V):
        r=np.linspace(max(w['b'],w['inn']),w['out'],200); e=[D(half(w,x)-true(w,x))*x for x in r]
        print(f"{w['N']}: middle {2*w['R']:.3f} outside {2*w['out']:.3f} bottom {2*w['inn']:.3f} across; tooth at middle {2*D(w['h'])*w['R']:.3f}, tip {2*D(half(w,w['out']))*w['out']:.3f}, foot {2*D(half(w,w['inn']))*w['inn']:.3f}, thinnest {min(2*D(half(w,x))*x for x in np.linspace(w['inn'],w['R'],99)):.3f}; c {w['c']:.4f} s {w['s']:.4f}; against involute {min(e):+.4f} to {max(e):+.4f}")
    for g in(0,.125,.25,.375,.5):
        q=run(W,V,APART+g); print(f'cloth {g}: teeth reach {2*LONG-g:.3f} into each other;',('least play %.3f, uneven %.3f / %.3f'%q) if q else 'JAMS')
