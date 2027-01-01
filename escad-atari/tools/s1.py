P=['SETA-STY-01','SETA-LINECO-01','SETA-LEN 12','SETA-SIZE 2.5','SETA-SCR 900','TEXT HOR']
def xy(x,y): return f'_xy,{x},{y}'
def line(x1,y1,x2,y2): return [xy(x1,y1),xy(x2,y2),'LINE']
def chain(*pts): return [xy(*p) for p in pts]+['LINE']
def circ(x,y,d): return [xy(x,y),f'CIRC {d}']
D={}
def add(n,*l,**k): D[n]=dict(b=P+[a for i in l for a in (i if isinstance(i,list) else [i])],**k)
base=line(0,0,40,30)
add('BASE',base)
add('DASHED',['SETA-STY-02'],base)
add('DOTTED',['SETA-STY-03'],base)
add('CENTRE',['SETA-STY-04'],base)
add('CHAIN',chain((0,0),(30,5),(40,25),(10,30)))
add('CLOSED',chain((0,0),(30,5),(40,25),(10,30),(0,0)))
add('SLOPEH',line(0,0,40,0),line(0,10,40,10.5))
add('NEGATIVE',line(-40,-30,-5,-12))
add('LARGE',line(0,0,100000,75000))
add('SMALL',line(0,0,0.004,0.003))
add('DECIMAL',line(1.234567,2.345678,45.678912,33.000001))
add('CIRCLE',circ(20,15,10))
add('CIRCBIG',circ(20,15,2000))
add('MANY',*[line(i%20*5,i//20*5,i%20*5+3,i//20*5+2) for i in range(300)],w=200)
