//// justify
begin(); v.SetTextFont("Arial", 0.25, 400, 0, 0, 0, 0);
var J = [0, 6, 2, 24, 30, 26, 8, 14, 10], N = ["Top left", "Top centre", "Top right", "Base left", "Base centre", "Base right", "Bottom left", "Bottom centre", "Bottom right"];
for (i = 0; i < 9; i++) { v.SetTextJust(J[i]); v.CreatePoint(4, 1 + i); v.CreateText(4, 1 + i, N[i]); }
end("justify");
//// fills
begin(); var T = [-1, 0, 1, 2, 3, 4, 5];
for (i = 0; i < 7; i++) { v.CreateRect(1, 1 + i * 1.3, 3, 2 + i * 1.3); v.SetFillColor(0); v.SetFillType(T[i]); say(v.CreateFill(v.GetLastElem())); }
for (i = 0; i < 7; i++) { v.StartPline(4, 1 + i * 1.3, true); v.AddPlineVertex(6, 1 + i * 1.3); v.AddPlineVertex(5, 2 + i * 1.3); v.EndPline(); v.SetFillColor(c[i]); v.SetFillType(T[i]); say(v.CreateFill(v.GetLastElem())); }
end("fills");
//// layers
begin(); v.CreateLine(1, 1, 7, 1);
say(v.AddLayer("WALLS"), v.SetCurrentLayer("WALLS"), v.SetLineColor(rgb(255,0,0)), v.CreateLine(1, 2, 7, 2), v.CreateCircle(2, 3, 0.5));
say(v.AddLayer("PIPES"), v.SetCurrentLayer("PIPES"), v.SetLineColor(rgb(0,0,255)), v.SetLineType(1), v.CreateLine(1, 4, 7, 4), v.SetLayerLock("PIPES", true));
say(v.AddLayer("NOTES"), v.SetCurrentLayer("NOTES"), v.CreateText(1, 5, "No print"), v.SetLayerPrint("NOTES", false));
say(v.AddLayer("HIDDEN"), v.SetCurrentLayer("HIDDEN"), v.CreateLine(1, 6, 7, 6), v.SetCurrentLayer("MAIN"), v.SetLayerOn("HIDDEN", false));
v.CreateLine(1, 7, 7, 7); say(v.AddLayer("EMPTY"), v.AddLayer("OLDNAME"), v.RenameLayer("OLDNAME", "NEWNAME"));
end("layers");
//// flag
begin(); v.CreateLine(1, 1, 1, 3); v.StartPline(1, 3, true); v.AddPlineVertex(2, 2.5); v.AddPlineVertex(1, 2); v.EndPline(); v.SetFillColor(rgb(255,0,0)); v.CreateFill(v.GetLastElem()); v.CreateCircle(1, 1, 0.1);
say(v.SetBasePt(1, 1), "sym", a.SaveDocumentAs("c:\\work\\flag.sym"));
//// symbols
begin(); say(v.CreateSymbol(2, 1, "c:\\work\\flag.sym", 0, 1, 1), v.CreateSymbol(5, 1, "c:\\work\\flag.sym", 0, 2, 2), v.CreateSymbol(3, 6, "c:\\work\\flag.sym", 45, 1, 1), v.CreateSymbol(6, 6, "c:\\work\\flag.sym", 0, 1, 2), v.CreateSymbol(3, 9, "c:\\work\\flag.sym", 0, -1, 1));
end("symbols");
//// bitmap
begin(); say(v.CreateBmp("c:\\work\\check.bmp", 1, 1, 3, 3, true), v.CreateBmp("c:\\work\\check.bmp", 4, 1, 7, 2, true), v.CreateBmp("c:\\work\\check.bmp", 1, 5, 3, 7, false));
end("bitmap");
//// settings
begin(); v.CreateLine(1, 1, 5, 5); say(v.SetGridParms(0.5, 0.25, 0.1, 0.2, 1), v.SetNumFmt(103, 3, 16, 46), v.SetBasePt(1.5, 2.5), v.SetPlotScale(2, 1), v.SetPlotOrigin(-1, -2), v.SetDimArrowScale(0.2), v.SetDimOffset(0.15), v.SetPointSize(0.3), v.SetTextHgt(0.4), v.SetSnapMode(603));
end("settings");
