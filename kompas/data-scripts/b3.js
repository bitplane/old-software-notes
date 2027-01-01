start();
function ln(x1,y1,x2,y2,s){ return d.ksLineSeg(x1,y1,x2,y2,s||1); }
function part(){ d.ksCircle(10,10,5,1); ln(0,0,20,3,2); }
function mac(){ R("m",d.ksMacro(0)); part(); return R("e",d.ksEndObj()); }
job("macro-one",function(){ mac(); });
job("macro-two",function(){ mac(); R("m",d.ksMacro(0)); d.ksCircle(40,10,5,1); ln(30,0,50,3,2); R("e",d.ksEndObj()); });
job("macro-moved",function(){ var m=mac(); R("mv",d.ksMoveObj(m,30,0)); });
job("macro-turned",function(){ var m=mac(); R("rot",d.ksRotateObj(m,0,0,90)); });
job("macro-scaled",function(){ var m=mac(); R("tr",d.ksTransformObj(m,0,0,0,0,0,2)); });
job("macro-nested",function(){ R("m",d.ksMacro(0)); ln(-5,-5,25,-5); mac(); R("e",d.ksEndObj()); });
job("group-named",function(){ var g=d.ksNewGroup(0); part(); d.ksEndGroup(); R("save",d.ksSaveGroup(g,"Pipes")); });
function ldim(x2,o,strl,flag){ var p=P(45),s=p.GetSPar(); s.Init(); set(s,{ps:0,basePoint:1,x1:0,y1:0,x2:x2,y2:0,dx:0,dy:12}); var g=p.GetDPar(); g.Init(); set(g,{pl1:false,pl2:false,pt1:1,pt2:1,textPos:0,textBase:0,shelfDir:0,ang:0,lenght:0}); var t=p.GetTPar(); t.Init(false); set(t,{style:3,sign:0,bitFlag:flag}); if(strl) strs(t.GetTextArr(),strl); ln(0,0,x2,0); R("dim",d.ksLinDimension(p)); }
job("dim-40",function(){ ldim(40,{},null,1); });
job("dim-42",function(){ ldim(42,{},null,1); });
job("dim-typed",function(){ ldim(40,{},["55"],0); });
job("many",function(){ for(var i=0;i<20;i++) for(var j=0;j<15;j++) d.ksCircle(10*i,10*j,3,1); });
job("everything",function(){ ln(0,0,100,0); ln(100,0,100,70); ln(100,70,0,70); ln(0,70,0,0); d.ksCircle(25,45,12,1); d.ksArcByAngle(25,45,18,0,180,1,2); d.ksHatch(0,45,3,0,0,0); d.ksCircle(70,45,12,1); d.ksEndObj(); d.ksColouring(0x00A000); ln(60,8,90,8); ln(90,8,75,25); ln(75,25,60,8); d.ksEndObj(); d.ksPoint(50,60,3); ln(5,45,45,45,3); d.ksText(8,8,0,7,1,0,"Everything"); mac(); ldim(100,{},null,1); });
// sheets
function sheet(n,fmt,lying,mult,f){ try{ d=k.Document2D(); var p=P(35); set(p,{type:1,regime:0,fileName:"",author:"",comment:""}); var s=p.GetLayoutParam(); s.Init(); s.layoutName=""; s.shtType=1; var q=s.GetSheetParam(); q.Init(); set(q,{format:fmt,multiply:mult,direct:lying}); R("new",d.ksCreateDocument(p)); if(f) f(); save(n+".cdw"); }catch(e){ L("ERR "+n+" "+e.message); try{d.ksCloseDocument();}catch(x){} } }
sheet("sheet-a0",0,false,1); sheet("sheet-a1",1,false,1); sheet("sheet-a2",2,false,1); sheet("sheet-a3-upright",3,false,1); sheet("sheet-a4-lying",4,true,1); sheet("sheet-a4x2",4,false,2);
function view(x,y,sc,ang,nm){ var p=P(8); set(p,{x:x,y:y,scale_:sc,angle:ang,name:nm,color:0,state:0}); R("view",d.ksCreateSheetView(p,1)); ln(0,0,40,10); d.ksCircle(20,20,10,1); ldim(40,{},null,1); }
sheet("view-1to1",4,false,1,function(){ view(60,150,1,0,"Front"); });
sheet("view-2to1",4,false,1,function(){ view(60,150,2,0,"Front"); });
sheet("view-turned",4,false,1,function(){ view(60,150,1,30,"Front"); });
