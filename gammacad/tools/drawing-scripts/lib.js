function begin() { a.NewDocument(); v = a.GetView(); }
function end(n) { v.ZoomPage(); v.Redraw(); say(n, "save", a.SaveDocumentAs("c:\\work\\" + n + ".gc1"), "dxf", v.DxfOut("c:\\work\\" + n + ".dxf")); }
function rgb(r, g, b) { return r + 256 * g + 65536 * b; }
var c=[rgb(255,0,0),rgb(0,255,0),rgb(0,0,255),rgb(255,255,0),rgb(0,255,255),rgb(255,0,255),rgb(128,128,128),rgb(18,52,86)];
