//// _lib
function rgb(r,g,b){return r+256*g+65536*b;}
var D="c:\\work\\d\\", PI=Math.PI;
function begin(){ a.NewDocument(); v=a.GetView(); }
function save(n,ext){ say("save", a.SaveDocumentAs(D+n+"."+(ext||"gc1")), a.Name); }
function end(n){ v.ZoomPage(); v.Redraw(); save(n); say("dxf", v.DxfOut(D+n+".dxf")); }
function base(){ begin(); v.CreateLine(1,1,4,3); return v.GetLastElem(); }
function sel(id){ v.ClearSel(); say("sel", v.AddToSel(id)); }
function wlayer(){ begin(); v.AddLayer("WALLS"); v.SetCurrentLayer("WALLS"); v.CreateLine(1,1,4,3); v.SetCurrentLayer("MAIN"); v.CreateLine(1,4,4,4); }
function rect(){ v.CreateRect(1,1,4,3); return v.GetLastElem(); }
function arial(h){ v.SetTextFont("Arial", h||0.3, 400, 0, 0, 0, 0); }
say("lib ok");
