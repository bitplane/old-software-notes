from mk import *
A,B=(0,0),(.6,.35); M=(.3,.175)
fresh()
def um():
    open_("JBASE"); fm("Dynamic/Mass/0","w:.6"); dlg("Mass"); fm("330,105","w:.3","shot:sh1","k:Tab","w:.2","shot:sh2","k:Tab","shot:sh3","k:Escape"); print(fm("dlg")); fm("k:Tab","k:Tab","w:.2","shot:sh4")
def dosim(kind,src,name,end,step):
    def f(): open_(src); sim(kind,0,end,step); fm("k:Tab"); ok(); time.sleep(3); fm("180,129","w:.5"); shot("sh_"+name); save(name)
    f.__name__=name; return f
def grav(): open_("JREV"); fm("Dynamic/Gravity","w:.6"); dlg("Gravity"); ok(); save("JREVG")
def undo():
    open_("JBASE"); fm(S(.9,.8),"w:.3","Edit/Cut","w:1","shot:sh5"); save("CUTPART"); 
    fm("180,129","Edit/Undo","w:1","shot:sh6"); save("CUTUNDO")
def cutm(): open_("JREV"); fm("%s"%S(*M),"w:.3","shot:sh7","Edit/Cut","w:1","shot:sh8"); save("CUTJOINT")
def planes():
    new(); part(XZ); rect(.5,.25,1.25,.75); shot("sh9"); extrude(0,.4); shot("sh10"); save("PLANEXZ")
def planes2():
    new(); part(YZ); rect(.5,.25,1.25,.75); shot("sh11"); extrude(0,.4); shot("sh12"); save("PLANEYZ")
each(dosim("Dynamic","JREVG","SWING",1,.1),dosim("QuasiStatic","JREVG","SETTLED",1,.5),dosim("Dynamic","MTRANS","SLIDE",1,.25),dosim("Dynamic","FSPRING","SPRINGY",1,.1),dosim("Dynamic","TGENERAL","TWIST",1,.1),undo,cutm,planes,planes2,um)
