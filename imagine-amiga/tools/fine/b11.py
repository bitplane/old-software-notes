exec(open(__file__.replace("b11","drv")).read())
clear(); obj_add(220); transform("size", "25", "25", "25"); save("sphere-perfect-r25.iob"); shot("m-sphere-perfect-r25")
clear(); obj_add(230); transform("trans", "0", "0", "-30"); save("ground-moved.iob"); shot("m-ground-moved")
primitive_ = None
clear(); primitive(582, 350, ("390,319", "4"), ("390,336", "4"), ok="430,384"); save("plane4x4.iob"); shot("m-plane4x4")
pickall(); d("447,104", "down:3", "447,176", "sleep:1", "600,176", "sleep:1", "shot:defm", "447,300", "up:3"); wait(2)
