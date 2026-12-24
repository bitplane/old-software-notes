//// symplain
begin(); say(v.CreateSymbol(2, 1, "c:\\work\\flag.sym", 0, 1, 1)); end("symbol-plain");
begin(); say(v.CreateSymbol(2, 1, "c:\\work\\flag.sym", 0, 2, 2)); end("symbol-uniform");
begin(); say(v.CreateSymbol(2, 1, "c:\\work\\flag.sym", 30, 1, 1)); end("symbol-turned");
//// leader
begin(); v.SetTextFont("Arial", 0.2, 400, 0, 0, 0, 0); v.SetDimArrowScale(0.2); say("leader", v.CreateLeader(1, 1, 3, 2, "Leader")); say("linear", v.CreateLinearDim(1, 5, 5, 5, 3, 4, 4.0, 0, "4.00")); end("dimapi");
begin(); v.SetTextFont("Arial", 0.2, 400, 0, 0, 0, 0); v.SetDimArrowScale(0.2); v.SetDimOffset(0.1); v.CreateRect(2, 3, 6, 5); v.CreateLine(2, 7, 5, 9); v.CreateCircle(6, 8, 0.75); v.ZoomPage(); v.Redraw();
