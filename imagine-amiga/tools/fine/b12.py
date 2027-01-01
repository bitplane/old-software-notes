exec(open(__file__.replace("b12","drv")).read())
click("561,406", 3) ; 
dxf("plane-polyface.dxf", "plane")
dxf("plane-3dface.dxf", "plane", ("381,382",))
dxf("plane-color-byobject.dxf", "plane-color", ("381,324",))
dxf("plane-layer-walls-color3.dxf", "plane", ("381,277", "381,335"), (("550,294", "WALLS"), ("640,351", "3")))
dxf("move-frac-3dface.dxf", "plane-move-frac", ("381,382",))
dxf("two-grouped-byname.dxf", "two-grouped", ("381,266", "381,324"))
dxf("twist90-polyface.dxf", "plane4x4-twist90", ("381,370",))
