//// h1
begin(); say(v.SetGridParms(0.5, 0.25, 0.125, 0.375, 1)); end("s-grid");
begin(); say(v.SetNumFmt(103, 3, 16, 46)); end("s-numfmt");
begin(); say(v.SetNumFmt(102, 5, 32, 44)); end("s-numfmt2");
begin(); say(v.SetBasePt(1.5, 2.5)); end("s-base");
begin(); say(v.SetPlotScale(2, 0)); end("s-scale");
begin(); say(v.SetPlotScale(2, 1)); end("s-metric");
begin(); say(v.SetPlotOrigin(-1, -2)); end("s-origin");
begin(); say(v.SetSnapMode(603)); end("s-snap");
//// sym1
begin(); say(v.CreateSymbol(2, 1, "c:\\work\\flag.sym", 0, 1, 1), v.CreateSymbol(5, 1, "c:\\work\\flag.sym", 0, 2, 2), v.CreateSymbol(3, 6, "c:\\work\\flag.sym", 45, 1, 1)); end("symbols1");
