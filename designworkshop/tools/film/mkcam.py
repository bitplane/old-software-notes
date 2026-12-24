"""mkcam.py NAME ex,ey,ez lx,ly,lz F CX CY - a camera file from an eye, a look point and the lens"""
import sys,numpy as np,os
def cam(e,l,f,cx,cy):
    e=np.array(e,float); d=np.array(l,float)-e; d/=np.linalg.norm(d); up=np.array([0,0,1.]); r=np.cross(up,d); r/=np.linalg.norm(r); u=np.cross(d,r)*1
    # x east, y south, z up is left-handed; right on the screen is up x forward there
    R=np.array([r,-u,d]) if u[2]>0 else np.array([r,u,d]); t=-R@e
    K=np.array([[f,0,cx],[0,f,cy],[0,0,1.]]); return K@np.c_[R,t]
if __name__=='__main__':
    n=sys.argv[1]; e,l=[[float(x) for x in a.split(',')] for a in sys.argv[2:4]]; np.savetxt(os.path.dirname(os.path.abspath(__file__))+f'/{n}.txt',cam(e,l,*map(float,sys.argv[4:7])))
