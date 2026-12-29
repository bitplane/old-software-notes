import os
import subprocess, sys
W=os.path.expanduser('~/work/draw4d-pro')
def find(s):
    def white(x,y):
        o=(y*1024+x)*3; return s[o]>200 and s[o+1]>200 and s[o+2]>200
    hits=[]
    for y in range(80,640):
        x=90
        while x<830:
            if white(x,y):
                e=x
                while e<900 and white(e,y): e+=1
                if 60<=e-x<=110:
                    c=(x+e)//2
                    if not white(x+8,y+7) and any(white(c,y+k) and white(x+8,y+k) for k in range(16,26)) and not white(x+8,y-3): hits.append((c,y+10))
                x=e
            x+=1
    return max(hits,key=lambda p:(p[1],p[0])) if hits else None
if __name__=='__main__':
    s=subprocess.run(['import','-display',':161','-window','root','-depth','8','rgb:-'],capture_output=True,check=True).stdout
    p=find(s)
    if p: subprocess.run(['python3',W+'/amiga/d3.py','161','%d,%d,1'%(p[0]+7,p[1]+2),'sleep:2']); print('accepted at',p)
    else: print('no ACCEPT found')
