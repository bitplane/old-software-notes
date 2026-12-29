def p(*a): return ''.join(f"{a[i]}\n{a[i+1]}\n" for i in range(0,len(a),2))
s=p(0,'SECTION',2,'HEADER',9,'$ACADVER',1,'AC1009',0,'ENDSEC',0,'SECTION',2,'TABLES',0,'TABLE',2,'LAYER',70,2)
for n,c in (('ONE',7),('TWO',1)): s+=p(0,'LAYER',2,n,70,0,62,c,6,'CONTINUOUS')
s+=p(0,'ENDTAB',0,'ENDSEC',0,'SECTION',2,'ENTITIES')
s+=p(0,'LINE',8,'ONE',10,0,20,0,11,4,21,0)
s+=p(0,'CIRCLE',8,'ONE',10,1,20,1.5,40,0.75)
s+=p(0,'ARC',8,'TWO',10,3,20,1.5,40,0.75,50,0,51,180)
s+=p(0,'TEXT',8,'TWO',10,0,20,-1,40,0.5,1,'OLDCAD TEST')
s+=p(0,'ENDSEC',0,'EOF')
open('imp/mc-in.dxf','w',newline='\r\n').write(s)
mp="""Procedure OldcadTest;
BEGIN
  MoveTo(0,0);
  LineTo(4,0);
  Rect(0,3,1,2);
  Oval(2,3,3,2);
  TextOrigin(0,-1);
  BeginText;
    'OLDCAD TEXT'
  EndText;
END;
Run(OldcadTest);
"""
open('imp/mc-in.txt','w',newline='\r').write(mp)
