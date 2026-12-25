from mk import *
fresh()
def P(v,p,name):
    def f():
        new(); fm("View/"+v,"w:.4"); part(p); rect(.5,.25,1.25,.75); shot("sh1" if v==XZ else "sh3"); extrude(0,.4); shot("sh2" if v==XZ else "sh4"); save(name)
    f.__name__=name; return f
def um():
    open_("JBASE"); fm("Dynamic/Mass/0","w:.6"); dlg("Mass"); fm("329,107","w:.4","shot:sh5","@0,0" ) if 0 else fm("331,106","w:.4","shot:sh5","k:Tab","k:Tab","k:Tab","w:.2","shot:sh6")
each(P(XZ,XZ,"PLANEXZ"),P(YZ,YZ,"PLANEYZ"),um)
