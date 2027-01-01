//// order-red-first
begin(); v.SetFillColor(rgb(255,0,0)); v.CreateRect(1,1,3,3); say(v.CreateFill(v.GetLastElem())); v.SetFillColor(rgb(0,0,255)); v.CreateRect(2,2,4,4); say(v.CreateFill(v.GetLastElem())); end("order-red-first");
//// order-blue-first
begin(); v.SetFillColor(rgb(0,0,255)); v.CreateRect(2,2,4,4); say(v.CreateFill(v.GetLastElem())); v.SetFillColor(rgb(255,0,0)); v.CreateRect(1,1,3,3); say(v.CreateFill(v.GetLastElem())); end("order-blue-first");
//// numbers-negative
begin(); v.CreateLine(-3,-2,-1,-1); v.CreateCircle(-2,-4,1); v.CreatePoint(-1.5,-0.5); v.ZoomExt(); v.Redraw(); save("numbers-negative"); v.DxfOut(D+"numbers-negative.dxf");
//// numbers-large
begin(); v.CreateLine(0,0,1000000,2000000); v.CreateCircle(500000,500000,123456.789); v.ZoomExt(); v.Redraw(); save("numbers-large"); v.DxfOut(D+"numbers-large.dxf");
//// numbers-small
begin(); v.CreateLine(0.000001,0.000002,0.000003,0.000004); v.CreateCircle(1,1,0.0001); v.ZoomPage(); v.Redraw(); save("numbers-small"); v.DxfOut(D+"numbers-small.dxf");
//// numbers-fraction
begin(); v.CreateLine(1.123456789012,2.000000001,3.3333333333333,6.6666666666667); end("numbers-fraction");
//// arc-base
begin(); v.CreateArc(3,3,4,3,3,4); end("arc-base");
//// arc-swapped
begin(); v.CreateArc(3,3,3,4,4,3); end("arc-swapped");
//// arc-across-zero
var h=Math.sqrt(0.5); begin(); v.CreateArc(3,3,3+h,3-h,3+h,3+h); end("arc-across-zero");
//// circle-base
begin(); v.CreateCircle(3,3,1); end("circle-base");
//// rect-base
begin(); rect(); end("rect-base");
//// rect-solid
begin(); v.SetFillColor(0); v.SetFillType(-1); say(v.CreateFill(rect())); end("rect-solid");
//// rect-solid-red
begin(); v.SetFillColor(rgb(255,0,0)); v.SetFillType(-1); say(v.CreateFill(rect())); end("rect-solid-red");
//// rect-hatch-cross
begin(); v.SetFillColor(0); v.SetFillType(4); say(v.CreateFill(rect())); end("rect-hatch-cross");
//// fill-hole
begin(); v.SetFillColor(rgb(128,128,128)); v.SetFillType(-1); v.CreateRect(1,1,5,5); say(v.CreateFill(v.GetLastElem())); v.SetFillColor(rgb(255,255,255)); v.CreateRect(2,2,4,4); say(v.CreateFill(v.GetLastElem())); end("fill-hole");
//// pline-open
begin(); v.StartPline(1,1,false); v.AddPlineVertex(3,1); v.AddPlineVertex(2,3); v.EndPline(); end("pline-open");
//// pline-closed
begin(); v.StartPline(1,1,true); v.AddPlineVertex(3,1); v.AddPlineVertex(2,3); v.EndPline(); end("pline-closed");
//// rect-exploded
begin(); say(v.Explode(rect())); end("rect-exploded");
//// corner-sharp
begin(); v.CreateLine(1,1,4,1); v.CreateLine(1,1,1,4); end("corner-sharp");
//// corner-filleted
begin(); v.CreateLine(1,1,4,1); var i1=v.GetLastElem(); v.CreateLine(1,1,1,4); var i2=v.GetLastElem(); say(v.SetFilletParms(0,0.5), v.Fillet(i1,i2,3,1,1,3)); end("corner-filleted");
//// line-broken
begin(); v.CreateLine(1,1,5,1); say(v.BreakMiddle(v.GetLastElem(),2,1,3,1)); end("line-broken");
//// line-extended
begin(); v.CreateLine(5,0.5,5,3); var b=v.GetLastElem(); v.CreateLine(1,1,3,1); say(v.Extend(b,v.GetLastElem(),3,1)); end("line-extended");
//// offset
begin(); v.CreateLine(1,1,4,1); say(v.Offset(v.GetLastElem(),0.5)); v.CreateCircle(3,4,1); say(v.Offset(v.GetLastElem(),0.5)); end("offset");
