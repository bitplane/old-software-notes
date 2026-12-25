"works out every line and face from the numbers in the program text and compares them with the DXF and RES files"
import math,os,re,subprocess
B=os.path.expanduser('~/tmp/varkon-learn/')
def dxf(n):
    L=[l.strip() for l in open(f'{B}exp/{n}.DXF')]; P=list(zip(L[::2],L[1::2])); E=[]
    for c,v in P:
        if c=='0': E.append([v,{}])
        elif E: E[-1][1].setdefault(c,v)
    return E
f=lambda *a: tuple(round(float(x),3)+0.0 for x in a)
for rows in (3,4,5):
    y=0; W=[f(-6,75,34,75)]; top=0; b=[]
    for i in range(1,15):
        if y+.75<=75: W+=[f(0,y,28,y),f(0,y+.75,28,y+.75)]; top=y+.75; b.append(y)
        y+=11.5 if i<=rows else 6
    W+=[f(x,0,x,top) for x in (0,28,-.75,28.75)]+[f(-.75,q,28.75,q) for q in (0,top)]
    D=[f(e['10'],e['20'],e['11'],e['21']) for k,e in dxf(f'pantry{rows}') if k=='LINE']
    o=subprocess.run(['python3','-I',B+'tools/varkon.py','--full']+[f'{B}save/pantry{rows}/pantry{rows}.{x}' for x in ('RES',)],capture_output=True,text=True).stdout
    R=[f(a,b_,c,d) for a,b_,c,d in re.findall(r' line .*?p1=\(([^,]+), ([^,]+), [^)]*\) p2=\(([^,]+), ([^,]+),',o)]
    print(rows,'boards at',b,'top',top,'lines',len(W),'DXF same',sorted(D)==sorted(W),'RES same',sorted(R)==sorted(W))
def cuboid(a,b,c,p):
    x,y,z=p; P=lambda i,j,k:(x+a*i,y+b*j,z+c*k)
    return [[P(*q) for q in s] for s in (((0,0,0),(0,1,0),(1,1,0),(1,0,0)),((0,0,1),(1,0,1),(1,1,1),(0,1,1)),((0,0,0),(1,0,0),(1,0,1),(0,0,1)),((0,1,0),(0,1,1),(1,1,1),(1,1,0)),((0,0,0),(0,0,1),(0,1,1),(0,1,0)),((1,0,0),(1,1,0),(1,1,1),(1,0,1)))]
def drum(h,w,p):
    x,y,z=p; c=[(x+w/2*math.cos(math.radians(45*i-22.5)),y,z-w/2*math.sin(math.radians(45*i-22.5))) for i in range(1,10)]; u=lambda q:(q[0],q[1]+h,q[2])
    return [[c[i],c[i+1],u(c[i+1]),u(c[i])] for i in range(8)]+[[u(c[i-1]) for i in s] for s in ((1,2,3,4),(4,5,8,1),(5,6,7,8))]
for n,small in (('pantryjars',4),('pantrytall',5.5)):
    F=[(8,q) for q in cuboid(38,4,15,(-5,75,-3))]; y=0; b=[]; J=[0,0]
    for i in range(1,21):
        nx=y+(9.5 if i<=4 else small)+2
        if y+.75<=75:
            F+=[(10,q) for q in cuboid(28,.75,11.25,(0,y,0))]; top=y+.75; b.append(y)
            if nx+.75<=75:
                for k in range(1,7 if i<=4 else 9):
                    h,w,c,p=(9.5,4.4,3,(4.6*k-2.1,y+.75,8.5)) if i<=4 else (small,3,5,(3.45*k-1.525,y+.75,9)); J[i>4]+=1
                    F+=[(c,q) for q in drum(h*.87,w,p)]+[(11,q) for q in drum(h*.13,w*.78,(p[0],p[1]+h*.87,p[2]))]
        y=nx
    F+=[(10,q) for x in (-.75,28) for q in cuboid(.75,top,11.25,(x,0,0))]
    D=[(int(e['62']),[tuple(float(e[g+s]) for g in '123') for s in '0123']) for k,e in dxf(n) if k=='3DFACE']
    from collections import Counter
    key=lambda c,q:(c,tuple(sorted(tuple(round(v*50) for v in p) for p in q)))
    w=0; left=list(D)
    for c,q in F:
        m=next((d for d in left if d[0]==c and all(any(math.dist(p,r)<1e-3 for r in d[1]) for p in q)),None)
        if m: left.remove(m)
        else: w+=1
    print(n,'boards at',b,'top',top,'jars',J,'faces worked out',len(F),'in DXF',len(D),'missing',w,'extra',len(left),'colours',Counter(c for c,_ in D))
    print([round(4.6*k-2.1,3) for k in range(1,7)],[round(3.45*k-1.525,3) for k in range(1,9)])
