//// defaults
begin(); say(v.SetLineColor(rgb(1,2,3)), v.SetLineType(3), v.SetLineWidth(0.05), v.SetTextFont("Arial", 0.3, 400, rgb(4,5,6), 0, 0, 0), v.SetTextHgt(0.35), v.SetTextWidth(1.5), v.SetTextAngle(30), v.SetTextOrient(45), v.SetTextJust(6), v.SetPointColor(rgb(7,8,9)), v.SetPointType(103), v.SetPointSize(0.25), v.SetFillColor(rgb(10,11,12)), v.SetFillType(4), v.SetDimArrowScale(0.15), v.SetDimOffset(0.12));
v.CreateText(1, 5, "Set"); end("defaults");
//// scaletext
begin(); v.SetPlotScale(4, 0); v.SetTextFont("Arial", 0.25, 400, 0, 0, 0, 0); v.CreateText(4, 4, "Scale 4"); v.CreateLine(4, 3, 8, 3); end("scaletext");
