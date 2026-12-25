start(); newsheet(4,false,"",14);
var a=k.ksGetApplication7(); L("app7"); var doc=a.ActiveDocument; L("doc"); var vm=doc.ViewsAndLayersManager; L("vm"); var vs=vm.Views; L("views "+vs.Count);
function view(x,y,sc,ang,name){ var v=vs.Add(1); v.X=x; v.Y=y; v.Scale=sc; v.Angle=ang; v.Name=name; v.Update(); L("view "+v.Number); return v; }
var v=view(40,200,1,0,"Front"); d.ksOpenView(v.Number); d.ksLineSeg(0,0,40,10,1); d.ksCircle(20,20,10,1);
v=view(120,200,0.5,30,"Half turned"); d.ksOpenView(v.Number); d.ksLineSeg(0,0,40,10,1); d.ksCircle(20,20,10,1);
v=view(60,100,5,0,"Detail"); d.ksOpenView(v.Number); d.ksLineSeg(0,0,8,2,1);
save("sheet-views.cdw");
