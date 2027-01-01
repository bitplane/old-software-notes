exec(open(__file__.replace("b13","drv")).read())
def reset_opts(): pass
dxf("move-frac-3dface-plain.dxf", "plane-move-frac", ("381,255", "381,312", "381,382"))
dxf("plane-polyface-walls-color3.dxf", "plane", ("381,277", "381,335", "381,370"), (("550,294", "WALLS"), ("640,351", "3")))
