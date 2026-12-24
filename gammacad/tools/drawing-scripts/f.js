//// symbols
begin(); say(v.CreateSymbol(2, 1, "c:\\work\\flag.sym", 0, 1, 1), v.CreateSymbol(5, 1, "c:\\work\\flag.sym", 0, 2, 2), v.CreateSymbol(3, 6, "c:\\work\\flag.sym", Math.PI / 4, 1, 1), v.CreateSymbol(6, 6, "c:\\work\\flag.sym", 0, 1, 2), v.CreateSymbol(3, 9, "c:\\work\\flag.sym", 0, -1, 1));
end("symbols");
//// edit1
begin(); v.CreateRect(1, 1, 3, 2); v.CreateCircle(2, 4, 0.5); v.CreateLine(1, 6, 4, 6); v.CreateLine(1, 7, 4, 8); v.CreateLine(4.5, 7, 6, 7); v.CreateLine(6.5, 7.5, 6.5, 9); v.CreateText(1, 9, "Words"); v.ZoomPage(); v.Redraw();
