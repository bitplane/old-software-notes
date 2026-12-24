function begin() { a.NewDocument(); v = a.GetView(); }
function end(n) { v.ZoomPage(); v.Redraw(); say(n, "save", a.SaveDocumentAs("c:\\work\\" + n + ".gc1"), "dxf", v.DxfOut("c:\\work\\" + n + ".dxf")); }
function rgb(r, g, b) { return r + 256 * g + 65536 * b; }
var i;
begin(); end("empty");
begin();
for (i = 0; i < 5; i++) { say("type", i, v.SetLineType(i), v.CreateLine(1, 1 + i / 2, 5, 1 + i / 2)); }
v.SetLineType(0);
var w = [0.05, 0.1, 0.2, 0.3];
for (i = 0; i < 4; i++) { v.SetLineWidth(w[i]); v.CreateLine(1, 4 + i / 2, 5, 4 + i / 2); }
v.SetLineType(1); say("dash wide", v.SetLineWidth(0.1), v.CreateLine(1, 6, 5, 6));
v.SetLineType(0); v.SetLineWidth(0);
var c = [rgb(255,0,0), rgb(0,255,0), rgb(0,0,255), rgb(255,255,0), rgb(0,255,255), rgb(255,0,255), rgb(128,128,128), rgb(18,52,86)];
for (i = 0; i < 8; i++) { v.SetLineColor(c[i]); v.CreateLine(1 + i / 2, 7, 1 + i / 2, 9); }
end("lines");
begin();
say(v.CreateArc(2, 2, 3, 2, 2, 3), v.CreateArc(5, 2, 5, 3, 5, 1), v.CreateArc(2, 5, 2, 4, 3, 5), v.CreateArc(5, 5, 6, 5, 5, 4));
v.SetLineType(2); v.SetLineColor(rgb(255,0,0)); v.CreateArc(2, 8, 3, 8, 1, 8);
v.SetLineType(0); v.SetLineWidth(0.1); v.SetLineColor(rgb(0,0,255)); v.CreateArc(5, 8, 6, 8, 4, 8);
v.SetLineWidth(0); v.SetLineColor(0); v.CreateCircle(7, 2, 0.5); v.SetLineWidth(0.1); v.SetLineColor(rgb(0,128,0)); v.CreateCircle(7, 5, 0.75);
v.SetLineWidth(0); v.SetLineType(3); v.CreateCircle(7, 8, 1);
end("arcs");
begin();
say(v.CreateEllipse(2, 2, 3.5, 2, 2, 3), v.CreateEllipse(6, 2, 6, 3.5, 6.5, 2), v.CreateEllipse(3, 6, 4, 7, 2.5, 6.5));
end("ellipses");
begin();
for (i = 0; i < 4; i++) { say("pt", i, v.SetPointType(101 + i), v.CreatePoint(1 + i, 1)); }
v.SetPointSize(0.5); v.SetPointColor(rgb(255,0,0)); for (i = 0; i < 4; i++) { v.SetPointType(101 + i); v.CreatePoint(1 + i, 3); }
end("points");
begin();
v.StartPline(1, 1, false); v.AddPlineVertex(2, 2); v.AddPlineVertex(3, 1); v.AddPlineVertex(4, 2); say("open", v.EndPline());
v.StartPline(1, 3, true); v.AddPlineVertex(2, 4); v.AddPlineVertex(3, 3); v.AddPlineVertex(4, 4); say("closed", v.EndPline());
v.CreateRect(1, 5, 4, 6);
v.SetLineWidth(0.1); v.SetLineColor(rgb(0,0,255)); v.CreateRect(5, 5, 7, 6);
v.SetLineWidth(0); v.SetLineType(1); v.SetLineColor(rgb(255,0,0)); v.CreateRect(5, 3, 7, 4);
end("polylines");
