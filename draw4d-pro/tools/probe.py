import os, subprocess, sys
W=os.path.expanduser('~/work/draw4d-pro'); J=W+'/amiga'
ROWS=[170,206,235,265,294,323,352,382,411,440,470,499,528]
P={}
for i,y in enumerate(ROWS): P['%dL'%(i+1)]=(867,y); P['%dR'%(i+1)]=(921,y)
P.update(X=(857,118),Y=(893,118),Z=(932,118),A1=(857,79),A2=(893,79),A3=(927,79),V=(895,95),prev=(861,558),num=(894,558),nxt=(930,558))
def d(*a): subprocess.run(['python3',J+'/d3.py','161',*a],check=True)
def grab(): return subprocess.run(['import','-display',':161','-window','root','-crop','920x680+50+40','-depth','8','rgb:-'],capture_output=True,check=True).stdout
btn=sys.argv[1]
for n in sys.argv[2:]:
    a=grab(); x,y=P[n]; d('%d,%d,%s'%(x,y,btn),'sleep:2.5','500,600','sleep:1'); b=grab()
    pts=[(i//3%920,i//3//920) for i in range(0,len(a),3) if a[i:i+3]!=b[i:i+3]]
    draw=[p for p in pts if p[0]<780 and p[1]>25]; title=[p for p in pts if p[1]<=18]; panel=[p for p in pts if p[0]>=790]
    print(n,len(pts),'draw',len(draw),'title',len(title),'panel',len(panel))
    if pts: d('shot:p%s-%s'%(btn,n))
    if len(draw)>6000:
        subprocess.run(['python3',W+'/find.py']); d('sleep:1','500,600','sleep:1'); c=grab()
        left=sum(1 for i in range(0,len(a),3) if a[i:i+3]!=c[i:i+3])
        print('after accept differs',left)
        if left>8000: print('STOP at',n); break
