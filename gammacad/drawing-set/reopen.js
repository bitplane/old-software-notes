//// _rlib
var opened=false; function count(){ var c={}, id=v.DwgGetFirst(), n=0; while(id && n<2000){ var t=v.GetElemType(id); c[t]=(c[t]||0)+1; n++; id=v.DwgGetNext(); } var s="n="+n; for(var k in c) s+=" "+k+":"+c[k]; return s; }
say("ok");
//// r-arc-across-zero
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\arc-across-zero.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-arc-base
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\arc-base.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-arc-swapped
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\arc-swapped.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-base-point
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\base-point.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-circle-base
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\circle-base.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-circle-symbol-once
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\circle-symbol-once.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-circle-symbol-twice
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\circle-symbol-twice.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-corner-filleted
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\corner-filleted.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-corner-sharp
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\corner-sharp.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-arrow-large
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-arrow-large.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-horizontal
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-horizontal.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-leader
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-leader.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-override
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-override.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-parallel
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-parallel.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-radial
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-radial.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dim-vertical
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dim-vertical.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-dxf-imported
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\dxf-imported.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-fill-hole
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\fill-hole.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-grid-shown
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\grid-shown.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-layer-locked
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\layer-locked.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-layer-noprint
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\layer-noprint.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-layer-off
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\layer-off.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-base
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-base.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-broken
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-broken.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-changed
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-changed.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-copied
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-copied.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-dash
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-dash.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-deleted
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-deleted.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-extended
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-extended.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-layer
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-layer.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-mirrored
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-mirrored.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-moved
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-moved.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-red
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-red.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-rotated
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-rotated.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-scaled
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-scaled.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-line-wide
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\line-wide.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-many-objects
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\many-objects.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-nest
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\nest.sym"); opened=ok; v=a.GetView(); v.Redraw(); say(ok, count());
//// r-numbers-fraction
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\numbers-fraction.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-numbers-large
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\numbers-large.gc1"); opened=ok; v=a.GetView(); v.Redraw(); say(ok, count());
//// r-numbers-negative
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\numbers-negative.gc1"); opened=ok; v=a.GetView(); v.Redraw(); say(ok, count());
//// r-numbers-small
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\numbers-small.gc1"); opened=ok; v=a.GetView(); v.Redraw(); say(ok, count());
//// r-offset
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\offset.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-order-blue-first
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\order-blue-first.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-order-red-first
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\order-red-first.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-page-a4
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\page-a4.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-page-landscape
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\page-landscape.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-page-origin
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\page-origin.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-pline-closed
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\pline-closed.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-pline-open
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\pline-open.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-plot-metric
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\plot-metric.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-plot-scale-4
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\plot-scale-4.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-rect-base
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\rect-base.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-rect-exploded
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\rect-exploded.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-rect-hatch-cross
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\rect-hatch-cross.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-rect-solid-red
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\rect-solid-red.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-rect-solid
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\rect-solid.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-round
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\round.sym"); opened=ok; v=a.GetView(); v.Redraw(); say(ok, count());
//// r-symbol-library
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\symbol-library.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-symbol-nested
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\symbol-nested.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-accents
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-accents.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-after-dxf
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-after-dxf.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-angle45
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-angle45.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-base
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-base.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-changed
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-changed.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-long
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-long.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-tall
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-tall.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-text-two-lines
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\text-two-lines.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-units-4-places
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\units-4-places.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-units-feet
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\units-feet.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-units-scientific
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\units-scientific.gc1"); opened=ok; v=a.GetView(); v.ZoomPage(); v.Redraw(); say(ok, count());
//// r-view-zoomed
if(opened) a.SaveDocument(); var ok=a.OpenDocument("c:\\work\\d2\\view-zoomed.gc1"); opened=ok; v=a.GetView(); v.Redraw(); say(ok, count());
