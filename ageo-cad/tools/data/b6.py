from h import *
def s(name, **kw):
    load("point-base"); proj(**kw); shot("p-" + name); projok(); save(name); shot("v-" + name)
s("set-units", units=1)
s("set-show-2", show=2)
s("set-grid-div", griddiv=40)
s("set-scale-decimal", scaledec=5)
new(); proj(minh=-100); projok(); add((60,60,-5)); save("point-z-negative-min"); shot("v-neg")
load("point-base"); proj(orient=1); nap(1); shot("orient")
