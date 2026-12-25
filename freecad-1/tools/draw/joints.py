from mk import *
A,B=(0,0),(.6,.35); M=(.3,.175)
fresh()
def jt(kind,name):
    def f(): open_("JBASE"); joint(kind,A,B); save(name)
    f.__name__=name; return f
def sf(): open_("JBASE"); joint("SpringDamper",A,B,"Dynamic/Force/"); dlg("Spring"); fm(F(12,.5,30,4),"k:Tab"); ok(); shot("sh1"); save("FSPRING")
def gf(): open_("JBASE"); joint("General",A,B,"Dynamic/Force/"); dlg("Force"); fm("t:12.5d","k:Tab","t:-3.0d","k:Tab"); ok(); shot("sh2"); save("FGENERAL")
def st(): open_("JBASE"); joint("SpringDamper",A,B,"Dynamic/Torque/"); dlg("Spring"); fm(F(12,45,30,4),"k:Tab"); ok(); shot("sh3"); save("TSPRING")
def gt(): open_("JBASE"); joint("General",A,B,"Dynamic/Torque/"); dlg("Force"); fm("t:12.5d","k:Tab","t:-3.0d","k:Tab"); ok(); shot("sh4"); save("TGENERAL")
def mg(): open_("JCYL"); fm("Kinematic/Motion/General","w:.2",S(*M),"w:1","shot:sh5"); print(fm("dlg")); fm("k:Return","w:1","shot:sh6"); print(fm("dlg"))
def mt(): open_("JCYL"); motion("TranslationalZ",M); shot("sh7"); print(fm("dlg")); fm("t:0.25d","k:Tab","t:0.5d","k:Tab"); ok(); save("MTRANS")
def um(): open_("JBASE"); fm("Dynamic/Mass/0","w:.6"); dlg("Mass"); fm("shot:sh8")
each(jt("Fixed","JFIX"),jt("PlanarXY","JPLA"),jt("RevoluteZ","JREV"),jt("Spherical","JSPH"),jt("TranslationalZ","JTRA"),jt("UniversalZ","JUNI"),sf,gf,st,gt,mt,mg,um)
