var D3, PT;
function new3(name,mark){ D3=k.Document3D(); D3.Create(false,true); D3.author=""; D3.comment=""; D3.UpdateDocumentParam(); PT=D3.GetPart(-1); PT.name=name||"Part"; PT.marking=mark||""; PT.Update(); }
function sketch(plane,f){ var e=PT.NewEntity(5), q=e.GetDefinition(); q.SetPlane(typeof plane=="number"?PT.GetDefaultEntity(plane):plane); e.Create(); d=q.BeginEdit(); f(); q.EndEdit(); return e; }
// kind 24 base, 25 add, 26 cut; dir 0 normal, 1 reverse, 2 both, 3 middle; end 0 blind, 1 through all
function extr(kind,sk,depth,o){ o=o||{}; var e=PT.NewEntity(kind), q=e.GetDefinition(); q.directionType=o.dir||0; if(kind==26) q.cut=true; q.SetSideParam((o.dir||0)!=1,o.end||0,depth,o.draft||0,!!o.out); if(o.thin) q.SetThinParam(true,0,o.thin,0); else q.SetThinParam(false,0,1,1); q.SetSketch(sk); R("extr",e.Create()); return e; }
function turn(kind,sk,ang,o){ o=o||{}; var e=PT.NewEntity(kind), q=e.GetDefinition(); q.directionType=0; q.toroidShapeType=!!o.tor; q.SetSideParam(true,ang); if(o.thin) q.SetThinParam(true,0,o.thin,0); else q.SetThinParam(false,0,1,1); q.SetSketch(sk); R("turn",e.Create()); return e; }
function at(x,y,z,typ){ var c=PT.EntityCollection(typ==null?6:typ); c.SelectByPoint(x,y,z); L("  at "+x+","+y+","+z+": "+c.GetCount()); return c.GetCount()?c.First():null; }
function save3(n){ R(n+" saved",D3.SaveAs(W+n)); D3.close(); }
function job3(n,f,name){ try{ new3(name||n); f(); save3(n+".m3d"); }catch(e){ L("ERR "+n+" "+e.number+" "+e.message); try{D3.close();}catch(x){} } }
function rect(x,y,w,h){ d.ksLineSeg(x,y,x+w,y,1); d.ksLineSeg(x+w,y,x+w,y+h,1); d.ksLineSeg(x+w,y+h,x,y+h,1); d.ksLineSeg(x,y+h,x,y,1); }
function plate(){ var s=sketch(1,function(){ d.ksLineSeg(0,0,60,0,1); d.ksLineSeg(60,0,60,20,1); d.ksLineSeg(60,20,20,40,1); d.ksLineSeg(20,40,0,40,1); d.ksLineSeg(0,40,0,0,1); }); return extr(24,s,10); }
