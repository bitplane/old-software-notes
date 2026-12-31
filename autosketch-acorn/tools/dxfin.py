import os,sys
def g(*p): return ''.join('%s\n%s\n'%(c,v) for c,v in p)
def w(n,ents,enc='latin-1'):
    h=open(os.environ['W']+'/rpc4/hostfs/Work/DXF/line,dea',encoding='latin-1',newline='').read(); i=h.index('ENTITIES'); nl='\r\n' if '\r\n' in h else '\n'
    s=h[:i].replace(nl,'\n')+'ENTITIES\n'+ents+g((0,'ENDSEC'),(0,'EOF'))
    s=s.replace('\n',nl)
    open(os.environ['W']+'/rpc4/hostfs/Work/DXF/'+n+',dea','w',encoding=enc,newline='').write(s)
def pl(pts,flag=0,extra=(),v=()):
    s=g((0,'POLYLINE'),(8,1),(66,1),(70,flag),*extra)
    for i,(x,y) in enumerate(pts): s+=g((0,'VERTEX'),(8,1),(10,x),(20,y),*(v[i] if i<len(v) else ()))
    return s+g((0,'SEQEND'),(8,1))
w('in_open',pl([(1,1),(4,1),(4,4),(7,4)]))
w('in_bulge',pl([(2,2),(6,2),(6,5),(2,5)],1,v=[((42,0.5),),(),((42,1),)]))
w('in_wide',pl([(1,1),(5,1),(5,4)],0,((40,.3),(41,.3))))
T=lambda y,t,*e: g((0,'TEXT'),(8,1),(10,1),(20,y),(40,.4),(1,t),*e)
w('in_accent',T(6,'\xe9\xe8\xfc\xf1\xdf \xa3 \xb1')+T(4,'caf\xe9'))
w('in_misc',g((0,'LINE'),(8,'WALLS'),(62,1),(10,1),(20,1),(11,5),(21,1))+g((0,'LINE'),(8,3),(62,200),(6,'DASHED'),(10,1),(20,2),(11,5),(21,2))+g((0,'ELLIPSE'),(8,1),(10,4),(20,4),(11,2),(21,0),(40,.5),(41,0),(42,6.28))+g((0,'SOLID'),(8,1),(10,6),(20,1),(11,8),(21,1),(12,6),(22,3),(13,8),(23,3))+g((0,'ARC'),(8,1),(10,4),(20,6),(40,1),(50,300),(51,60)))
