function mode3(x, on) { if ((x.Views.Count > 1) != on) x.RunBasicCAD("c:\\work\\mode.bsc"); }  // 3-D mode has four windows; the mode carries over to the next new drawing
function T(n,f){ try { say(n, f()); } catch(e) { say(n, "ERR", e.message); } }
function save(x, name) { var D = "c:\\d\\" + name, F = function(){ return x.File };
  T("dcd", function(){ x.SaveAs(D + ".dcd", 0, 0); return "ok" }); T("dc3000", function(){ x.SaveAs(D + "-3000.dc", 0, 3); return "ok" });
  T("dxf", function(){ return x.File.ExportDXF(D + ".dxf", 7, false) }); T("dwg", function(){ return x.File.ExportDWG(D + ".dwg", 7) });
  T("igs", function(){ return x.File.ExportIGES(D + ".igs") }); T("wmf", function(){ return x.File.ExportWMF(D + ".wmf") });
  T("rib", function(){ return x.File.ExportRIB(D + ".rib") }); T("wrl", function(){ return x.File.ExportVRML(D + ".wrl") });
  T("dc2000", function(){ x.SaveAs(D + "-2000.dc", 0, 2); return "ok" }); T("dc97", function(){ x.SaveAs(D + "-97.dc", 0, 1); return "ok" });
  T("dc3", function(){ x.SaveAs(D + ".dc3", 0, 0); return "ok" }); T("dc2", function(){ x.SaveAs(D + ".dc2", 0, 0); return "ok" }); }
function make(name) { var x = a.Documents.Add(); x.Option.SavePreview = false; x.SaveEmptyFile = true; x.SilentMode = true;
  mode3(x, typeof three != "undefined"); if (typeof pre != "undefined") pre(x); x.RunBasicCAD("c:\\work\\" + name + ".bsc"); if (typeof post != "undefined") post(x); say(name, x.Entities.Count, "objects"); save(x, name); return x; }
function closeall() { var i; for (i = 0; i < 9 && a.Documents.Count > 0; i++) try { a.ActiveDocument.Close(false, ""); } catch (e) { break; } say("open", a.Documents.Count); }
