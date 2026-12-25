start(); var a,q,n=0;
job3("solid-clip",function(){ s=sketch(1,function(){ rect(-30,-20,60,40); }); extr(24,s,8); s=extr(25,sketch(at(0,0,8),function(){ rect(15,-15,10,30); }),14); e=PT.NewEntity(48); q=e.GetDefinition(); q.SetPlane(PT.GetDefaultEntity(3)); q.GetOperationArray().Add(s); R("mirror",e.Create()); extr(26,sketch(at(0,0,8),function(){ d.ksCircle(0,0,6,1); }),10,{end:1}); },"Clip");
newsheet(4,false); a=P(122); set(a,{fileName:W+"solid-clip.m3d"}); a.projectionName="#Спереди"; q=a.GetViewParam(); q.Init(); q.x=60; q.y=200; q.scale_=1; q.state=0; q.name="Main";
a.visibleLinesStyle=1; a.hiddenLinesStyle=4; a.hiddenLinesShow=true; a.projBodies=true;
R("views",d.ksCreateSheetStandartViews(a,1+4+8,30,30)); save("sheet-from-part.cdw");
