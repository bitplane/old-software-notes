import sys
def w(p,ents):
    g=lambda *a:''.join('%s\n%s\n'%(a[i],a[i+1]) for i in range(0,len(a),2))
    s=g(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1009',0,'ENDSEC')
    s+=g(0,'SECTION',2,'TABLES',0,'TABLE',2,'LTYPE',70,1,0,'LTYPE',2,'CONTINUOUS',70,0,3,'Solid line',72,65,73,0,40,0.0,0,'ENDTAB')
    s+=g(0,'TABLE',2,'LAYER',70,1,0,'LAYER',2,'0',70,0,62,7,6,'CONTINUOUS',0,'ENDTAB')
    s+=g(0,'ENDSEC')
    s+=g(0,'SECTION',2,'BLOCKS',0,'ENDSEC',0,'SECTION',2,'ENTITIES')
    for e in ents:
        s+=''.join('%s\n%s\n'%kv for kv in e)
    s+='0\nENDSEC\n0\nEOF\n'
    open(p,'w',newline='\r\n').write(s)
line=[(0,'LINE'),(8,'0'),(10,0),(20,0),(11,400),(21,0)]
circ=[(0,'CIRCLE'),(8,'0'),(10,100),(20,200),(40,80)]
arc=[(0,'ARC'),(8,'0'),(10,300),(20,200),(40,80),(50,0),(51,90)]
text=[(0,'TEXT'),(8,'0'),(10,0),(20,350),(40,40),(1,'TEST DXF 1')]
pl=[(0,'POLYLINE'),(8,'0'),(66,1),(70,1),(0,'VERTEX'),(8,'0'),(10,500),(20,0),(0,'VERTEX'),(8,'0'),(10,700),(20,0),(0,'VERTEX'),(8,'0'),(10,600),(20,150),(0,'SEQEND'),(8,'0')]
lw=[(0,'LWPOLYLINE'),(8,'0'),(90,3),(70,0),(10,500),(20,250),(10,600),(20,350),(10,700),(20,250)]
w(sys.argv[1]+'/test1.dxf',[line,circ,arc,text])
w(sys.argv[1]+'/test2.dxf',[line,pl,lw])
w(sys.argv[1]+'/test3.dxf',[line])
w(sys.argv[1]+'/test4.dxf',[line,circ,arc])
w(sys.argv[1]+'/test5.dxf',[line,text])

w(sys.argv[1]+'/test6.dxf',[circ])
w(sys.argv[1]+'/test7.dxf',[pl])
w(sys.argv[1]+'/test8.dxf',[line,text+[(7,'STANDARD')]])
q=open(sys.argv[1]+'/test8.dxf',newline='').read()
st='\r\n'.join('0 TABLE 2 STYLE 70 1 0 STYLE 2 STANDARD 70 0 40 0.0 41 1.0 50 0.0 71 0 42 40.0 3 txt 4 @ 0 ENDTAB'.replace('@','').split(' '))
st=st.replace('\r\n4\r\n\r\n','\r\n4\r\n\r\n')+'\r\n'
q=q.replace('0\r\nENDSEC\r\n0\r\nSECTION\r\n2\r\nBLOCKS',st+'0\r\nENDSEC\r\n0\r\nSECTION\r\n2\r\nBLOCKS',1)
open(sys.argv[1]+'/test8.dxf','w',newline='').write(q)
circz=circ[:4]+[(30,0.0)]+circ[4:]
plz=[(0,'POLYLINE'),(8,'0'),(66,1),(10,0.0),(20,0.0),(30,0.0),(70,1)]+[x for p in ((500,0),(700,0),(600,150)) for x in ((0,'VERTEX'),(8,'0'),(10,p[0]),(20,p[1]),(30,0.0))]+[(0,'SEQEND'),(8,'0')]
w(sys.argv[1]+'/test9.dxf',[line,circz])
w(sys.argv[1]+'/test10.dxf',[line,plz])
arcz=arc[:4]+[(30,0.0)]+arc[4:]
w(sys.argv[1]+'/test11.dxf',[line,circz,arcz,plz])
