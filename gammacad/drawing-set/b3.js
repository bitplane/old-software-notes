//// corner-filleted
begin(); v.CreateLine(1,1,4,1); var i1=v.GetLastElem(); v.CreateLine(1,1,1,4); var i2=v.GetLastElem(); say(i1,i2,v.SetFilletParms(1,0.5), v.Fillet(i1,i2,3,1,1,3)); end("corner-filleted");
//// numbers-small
begin(); v.CreateLine(0.000001,0.000002,0.000003,0.000004); v.CreateCircle(0.000002,0.000002,0.000001); say(v.ZoomWin(0,0,0.000006,0.000005)); v.Redraw(); save("numbers-small"); v.DxfOut(D+"numbers-small.dxf");
