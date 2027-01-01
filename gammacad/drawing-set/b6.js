//// text-two-lines
begin(); arial(); say(v.CreateText(1,3,"first\r\nsecond")); end("text-two-lines");
//// text-after-dxf
begin(); arial(); v.CreateText(1,1,"Test"); v.ZoomPage(); v.Redraw(); say(v.DxfOut(D+"text-after-dxf.dxf")); save("text-after-dxf");
