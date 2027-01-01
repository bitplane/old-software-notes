exec(open(__file__.replace("b6","drv")).read())
def move_(x, y, z): transform("trans", x, y, z)
clear(); load("plane.iob"); menu(447, 381, 470, 3); click("514,228", 1); d("amiga:x", "@7", "Return"); wait(3); save("plane-face-random.iob"); shot("m-plane-face-random")
# two separate objects
clear(); load("plane-name.iob"); move_("200", "0", "0"); load("plane.iob"); save("two-objects.iob"); shot("m-two-objects")
d("amiga:g"); wait(3); save("two-grouped.iob"); shot("m-two-grouped")
load("plane-color.iob", pick=False); pickall(); d("amiga:g"); wait(3); save("group-nested.iob"); shot("m-group-nested")
d("amiga:y"); wait(3); save("group-ungrouped.iob"); shot("m-group-ungrouped")
clear(); load("plane.iob"); d("447,104", "down:3", "447,152", "sleep:1", "600,152", "sleep:1", "shot:make", "600,400", "up:3"); wait(2)
