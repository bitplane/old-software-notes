//// plot-scale-4
base(); say(v.SetPlotScale(4,0)); end("plot-scale-4");
//// plot-metric
base(); say(v.SetPlotScale(1,1)); end("plot-metric");
//// page-origin
base(); say(v.SetPlotOrigin(-2,-3)); end("page-origin");
//// units-feet
base(); say(v.SetNumFmt(103,2,16,46)); end("units-feet");
//// units-scientific
base(); say(v.SetNumFmt(102,2,16,46)); end("units-scientific");
//// units-4-places
base(); say(v.SetNumFmt(101,4,16,46)); end("units-4-places");
//// grid-shown
base(); say(v.SetGridParms(0.5,0.5,0,0,1)); end("grid-shown");
//// base-point
base(); say(v.SetBasePt(2,2.5)); end("base-point");
//// view-zoomed
base(); say(v.ZoomWin(0,0,2,2)); v.Redraw(); save("view-zoomed"); v.DxfOut(D+"view-zoomed.dxf");
//// many-objects
begin(); var c=[0,rgb(255,0,0),rgb(0,128,0),rgb(0,0,255)];
for(var j=0;j<20;j++){ v.SetLineColor(c[j%4]); for(var i=0;i<10;i++){ var x=0.5+i*0.75,y=0.5+j*0.5; v.CreateLine(x,y,x+0.5,y+0.25); v.CreateCircle(x+0.25,y+0.25,0.1); } } end("many-objects");
//// dxf-imported
begin(); say(v.DxfIn("c:\\work\\objects.dxf")); end("dxf-imported");
