//// line-red
begin(); v.SetLineColor(rgb(255,0,0)); v.CreateLine(1,1,4,3); end("line-red");
//// line-dash
begin(); v.SetLineType(1); v.CreateLine(1,1,4,3); end("line-dash");
//// line-wide
begin(); v.SetLineWidth(0.1); v.CreateLine(1,1,4,3); end("line-wide");
//// line-layer
wlayer(); end("line-layer");
//// layer-off
wlayer(); say(v.SetLayerOn("WALLS",false)); end("layer-off");
//// layer-locked
wlayer(); say(v.SetLayerLock("WALLS",true)); end("layer-locked");
//// layer-noprint
wlayer(); say(v.SetLayerPrint("WALLS",false)); end("layer-noprint");
//// line-moved
sel(base()); say(v.MoveSel(0,0,1,2)); v.ClearSel(); end("line-moved");
//// line-copied
sel(base()); say(v.CopySel(0,0,1,2)); v.ClearSel(); end("line-copied");
//// line-rotated
sel(base()); say(v.RotateSel(1,1,90)); v.ClearSel(); end("line-rotated");
//// line-scaled
sel(base()); say(v.ScaleSel(1,1,2,2)); v.ClearSel(); end("line-scaled");
//// line-mirrored
sel(base()); say(v.MirrorSel(5,0,5,10,true)); v.ClearSel(); end("line-mirrored");
//// line-deleted
var id=base(); v.CreateLine(1,4,4,4); sel(id); say(v.DelSel()); end("line-deleted");
//// line-changed
sel(base()); say(v.ChangeLineColor(rgb(255,0,0))); v.ClearSel(); end("line-changed");
