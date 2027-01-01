//// _arrow
begin(); v.SetFillColor(0); v.StartPline(0,0,true); v.AddPlineVertex(1,0.2); v.AddPlineVertex(1,-0.2); v.EndPline(); v.CreateFill(v.GetLastElem()); v.SetBasePt(0,0); say(a.SaveDocumentAs("c:\\Program Files\\Gamma Software\\GammaCAD PRO 3\\D_ARROW.SYM"));
//// symbol-circle-file
begin(); v.CreateCircle(0,0,0.5); v.CreateLine(0,0,1,0); v.SetBasePt(0,0); v.ZoomExt(); v.Redraw(); save("round","sym");
//// symbol-nested-file
begin(); v.CreateSymbol(1,1,D+"round.sym",0,1,1); v.CreateRect(0.25,0.25,2.5,1.75); v.SetBasePt(1,1); v.ZoomExt(); v.Redraw(); save("nest","sym");
//// circle-symbol-once
begin(); say(v.CreateSymbol(2,2,D+"round.sym",0,1,1)); end("circle-symbol-once");
//// circle-symbol-twice
begin(); say(v.CreateSymbol(2,2,D+"round.sym",0,1,1), v.CreateSymbol(5,2,D+"round.sym",0,2,2)); end("circle-symbol-twice");
//// symbol-nested
begin(); say(v.CreateSymbol(3,3,D+"nest.sym",0,1,1), v.CreateSymbol(3,6,D+"nest.sym",0,2,2)); end("symbol-nested");
//// symbol-library
begin(); var S="c:\\Program Files\\Gamma Software\\GammaCAD PRO 3\\Symbols\\"; say(v.CreateSymbol(3,3,S+"CAR.SYM",0,1,1), v.CreateSymbol(5,6,S+"N_ARROW.SYM",0,1,1)); end("symbol-library");
//// text-base
begin(); arial(); v.CreateText(1,1,"Test"); end("text-base");
//// text-angle45
begin(); arial(); v.SetTextAngle(45); v.CreateText(1,1,"Test"); end("text-angle45");
//// text-tall
begin(); arial(0.6); v.CreateText(1,1,"Test"); end("text-tall");
//// text-changed
begin(); arial(); v.CreateText(1,1,"Test"); say(v.ChangeText(v.GetLastElem(),"Changed")); v.ClearSel(); end("text-changed");
//// text-accents
begin(); arial(); v.CreateText(1,1,"\u00c0\u00e9\u00ee\u00f5\u00fc \u00e7\u00f1\u00df\u00d8"); v.CreateText(1,2,"45\u00b0 \u00b12 \u00b5m \u00a3 \u20ac"); end("text-accents");
//// text-long
begin(); arial(0.1); var s=""; for(var i=0;i<30;i++) s+="word"+i+" "; v.CreateText(0.5,5,s); say(s.length); end("text-long");
//// text-empty
begin(); arial(); say(v.CreateText(1,1,""), v.GetLastElem()); v.CreateLine(1,2,4,2); end("text-empty");
//// text-two-lines
begin(); arial(); v.CreateText(1,3,"first\r\nsecond"); end("text-two-lines");
//// text-after-dxf
begin(); arial(); v.CreateText(1,1,"Test"); v.ZoomPage(); v.Redraw(); say(v.DxfOut(D+"text-after-dxf.dxf")); save("text-after-dxf");
