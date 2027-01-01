start();
function ln(x1,y1,x2,y2,s){ return d.ksLineSeg(x1,y1,x2,y2,s||1); }
function strs(a,z){ var c=P(111); for(var i=0;i<z.length;i++){ c.str=z[i]; a.ksAddArrayItem(-1,c);} return a; }
function part(){ d.ksCircle(10,10,5,1); ln(0,0,20,3,2); }
job("macro-scaled",function(){ R("mtr",d.ksMtr(0,0,0,2,1)); R("m",d.ksMacro(0)); part(); R("e",d.ksEndObj()); d.ksDeleteMtr(); });
function ldim(x2,strl,flag){ var p=P(45),s=p.GetSPar(); s.Init(); set(s,{ps:0,basePoint:1,x1:0,y1:0,x2:x2,y2:0,dx:0,dy:12}); var g=p.GetDPar(); g.Init(); set(g,{pl1:false,pl2:false,pt1:1,pt2:1,textPos:0,textBase:0,shelfDir:0,ang:0,lenght:0}); var t=p.GetTPar(); t.Init(false); set(t,{style:3,sign:0,bitFlag:flag}); if(strl) strs(t.GetTextArr(),strl); ln(0,0,x2,0); R("dim",d.ksLinDimension(p)); }
job("dim-typed",function(){ ldim(40,["55"],0); });
job("order-line-first",function(){ ln(-20,0,20,0); d.ksColouring(0x0000FF); d.ksCircle(0,0,10,1); d.ksEndObj(); });
job("order-fill-first",function(){ d.ksColouring(0x0000FF); d.ksCircle(0,0,10,1); d.ksEndObj(); ln(-20,0,20,0); });
var a=k.ksGetApplication7();
function sheet(n,f){ try{ R("new",newsheet(4,false,"",1)); var vs=a.ActiveDocument.ViewsAndLayersManager.Views; f(vs); save(n+".cdw"); }catch(e){ L("ERR "+n+" "+e.number+" "+e.message); try{d.ksCloseDocument();}catch(x){} } }
function view(vs,x,y,sc,ang,name){ var v=vs.Add(1); v.X=x; v.Y=y; v.Scale=sc; v.Angle=ang; v.Name=name; v.Update(); d.ksOpenView(v.Number); ln(0,0,40,10); d.ksCircle(20,20,10,1); ldim(40,null,1); }
sheet("view-1to1",function(vs){ view(vs,60,150,1,0,"Front"); });
sheet("view-2to1",function(vs){ view(vs,60,150,2,0,"Front"); });
sheet("view-half",function(vs){ view(vs,60,150,0.5,0,"Front"); });
sheet("view-turned",function(vs){ view(vs,60,150,1,30,"Front"); });
sheet("view-renamed",function(vs){ view(vs,60,150,1,0,"Side"); });
