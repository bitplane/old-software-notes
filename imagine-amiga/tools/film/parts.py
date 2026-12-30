# the take, part by part (read by film.py)
FULL = [68, 100, 888, 462]
TITLE = [180, 100, 660, 268]
DETAIL = FULL
FRONT = [90, 328, 480, 194]
SKYV = [115, 190, 790, 260]
LOW = [72, 300, 640, 262]
REQ = [180, 150, 600, 285]

def boot():
    nap(6); raw_move((500, 300)); x("mousedown", 1); nap(.3); x("mouseup", 1); nap(8); still("title")

def project():
    cue("project", FULL)
    menu((162,104), [(179,118)], 5, "newreq")
    field(535,275, "Work:", "drawer")
    field(500,386, "prize", "file")
    wait(5, "made")
    cue("editor", FULL)
    amiga("2", 10, "detail")
    cue("zoom", FULL)
    amiga("i", 3); amiga("i", 3, "zoomed")

def post():
    cue("post_add", FULL)
    menu((297,104), [(310,207), (460,209), (460,239)], 5, "prim")
    click(438,320, 4, "tube")
    cue("post_params", REQ)
    field(392,285, "28.28", "radius")
    field(392,304, "40", "height")
    field(390,322, "4", "sections")
    click(368,356, 1.2, "stagger")
    click(362,371, 1.2, "bottom")
    click(539,371, 1.2, "top")
    click(437,388, 6, "posted")
    cue("post_move", FULL)
    menu((567,104), [(567,119)], 3, "picked")
    menu((297,104), [(320,224)], 5, "trans")
    click(366,303, 1.2, "translate")
    field(592,314, "-80", "z")
    click(430,373, 6, "moved")
    cue("post_paint", REQ)
    click(230,550, 5, "attr")
    click(233,374, 1.5, "phong")
    click(278,480, 5, "attrok")

PTS = [(0,-40),(22,-40),(22,-34),(16,-31),(9,-24),(9,-18),(15,-15),(15,-12),(10,-9),(19,-2),(24,8),(22,18),(15,26),(6,31),(4,34),(7,37),(0,40)]
def pos(r, z): return (round(302 + 2.77*r), round(427 - 1.98*z))

def knob():
    cue("axis", FULL)
    menu((297,104), [(310,207), (460,209)], 4, "axis")
    point(302,427, 3, "axispicked")
    cue("lines", FULL)
    menu((364,104), [(380,206)], 3, "addlines")
    view(FRONT)
    cue("base", FRONT)
    for p in PTS[:3]: point(*pos(*p), tag="pt")
    cue("neck", FRONT)
    for p in PTS[3:9]: point(*pos(*p), tag="pt")
    cue("belly", FRONT)
    for p in PTS[9:]: point(*pos(*p), tag="pt")
    cue("half", FRONT)
    wait(1, "half")
    cue("spin", FULL)
    menu((364,104), [(380,119)], 3, "pickgroups")
    menu((447,104), [(468,165)], 4, "mold")
    click(489,343, 4, "spinreq")
    field(583,328, "24", "sections")
    click(420,353, 8, "spun")
    cue("spun", FULL)
    wait(1, "spun")

def paint():
    cue("paint", REQ)
    click(230,550, 5, "attr")
    field(420,190, "PRIZE", "name")
    click(236,275, 1.2, "color")
    field(305,205, "170", "red")
    field(305,219, "25", "green")
    field(305,233, "15", "blue")
    cue("gloss", REQ)
    click(236,307, 1.2, "specular")
    field(305,253, "160", "specv")
    click(278,480, 5, "attrok")

def saveas(name):
    menu((297,104), [(310,131)], 5, "savereq")
    field(535,275, "Work:", "drawer")
    field(500,386, name, "file")
    wait(5, "saved")

def save():
    cue("save", FULL)
    menu((567,104), [(567,119)], 3, "pickedall")
    amiga("g", 3, "grouped")
    cue("lift", FULL)
    menu((297,104), [(320,224)], 5, "trans")
    click(366,303, 1.2, "translate")
    field(592,314, "80", "z")
    click(430,373, 6, "lifted")
    saveas("trophy.iob")

def ground():
    cue("ground", FULL)
    amiga("d", 4, "cleared")
    menu((297,104), [(310,207), (460,209), (460,229)], 4, "ground")
    menu((567,104), [(567,119)], 3, "picked")
    cue("grass", REQ)
    click(230,550, 5, "attr")
    field(420,190, "GRASS", "name")
    click(236,275, 1.2, "color")
    field(305,205, "60", "red")
    field(305,219, "130", "green")
    field(305,233, "35", "blue")
    click(278,480, 5, "attrok")
    saveas("turf.iob")

def load(name, y):
    menu((297,104), [(300,120)], 5, "loadreq")
    click(385,y, 2, "chose")
    click(362,401, 6, "layer")
    click(510,228, .8); key("Return"); wait(7, "info")
    click(410,417, 8, "loaded")

def stage():
    cue("stage_open", FULL)
    menu((127,104), [(137,150)], 5, "quitask")
    click(113,161, 9, "stage")
    cue("load", FULL)
    load("trophy.iob", 291)
    cue("load2", FULL)
    load("turf.iob", 301)

def light():
    cue("light", FULL)
    menu((297,104), [(300,131), (450,131), (450,141)], 5, "lightreq")
    click(306,340, 1.5, "shadows")
    click(416,428, 6, "lit")
    amiga("s", 4, "stagesaved")

def sky():
    cue("action", FULL)
    menu((127,104), [(137,161)], 9, "action")
    cue("camera", FULL)
    click(296,189, 5, "camposn")
    field(575,283, "200", "cx")
    field(575,298, "-400", "cy")
    field(575,313, "130", "cz")
    click(427,401, 4, "camok")
    click(296,198, 5, "camalign")
    field(575,283, "-8.9", "ax")
    field(575,313, "26.57", "az")
    click(427,401, 4, "alignok")
    cue("sky", SKYV)
    click(293,268, 5, "globals")
    for px, vals in ((279, (75,75,90)), (462, (200,225,250)), (649, (50,100,205))):
        for py, v in zip((301,316,331), vals): field(px, py, str(v), "sky")
    click(366,418, 5, "skyok")
    sun()

def sun():
    cue("sun", FULL)
    click(934,475, 4, "scrolled")
    click(296,365, 5, "posn")
    field(575,283, "-80", "x")
    field(575,298, "-340", "y")
    field(575,313, "300", "z")
    click(427,401, 4, "posnok")
    amiga("s", 4, "saved")

def sub():
    cue("sub", FULL)
    menu((127,104), [(137,119)], 8, "projed")
    click(301,186, 5, "newsub")
    field(500,385, "proof", "subname")
    wait(5, "params")
    cue("trace", FULL)
    click(721,245, 1.5, "trace")
    field(478,266, "640", "w")
    field(478,283, "400", "h")
    click(490,381, 1.2, "ilbm24")
    click(425,395, 1.2, "aacs")
    click(621,395, 1.2, "hires")
    click(736,395, 1.2, "lace")
    click(383,459, 6, "subok")

def busy():
    out = subprocess.run("import -window root -crop 300x90+360+285 -format '%[fx:mean.r-mean.b]' info:-",
                         shell=True, capture_output=True, text=True, timeout=200).stdout
    return float(out or 1) > .04

def render():
    cue("range", FULL)
    click(575,416, 3, "range")
    typ("1,1,1", tag="ranged")
    cue("generate", FULL)
    click(167,416, 5, "palette")
    click(511,301, 25, "generating")
    cue("waiting", FULL)
    wait(20, "progress")
    t = time.time()
    while busy():
        nap(30)
        if time.time() - t > 5000: raise SystemExit("render did not finish")
    print("render seconds", int(time.time() - t), flush=True)
    add("cut")
    cue("done", FULL)
    wait(8, "rendered")

def show():
    cue("show", FULL)
    move(301,416); raw_move((301,416)); nap(.3); x("mousedown", 1); nap(.3); add("press", f=grab()); x("mouseup", 1); nap(60)
    raw_move(PARK); nap(2); add("still", f=grab(), tag="picture")

def prep():
    """not filmed: a clean project and the screen as the ground part left it"""
    menu((162,104), [(179,118)], 5)
    field(535,275, "Work:"); field(500,386, "prize"); wait(5)
    amiga("2", 8); amiga("i", 3); amiga("i", 3)
    menu((297,104), [(310,119)], 5)
    field(535,275, "Work:"); field(500,386, "turf.iob"); wait(8)
    menu((567,104), [(567,119)], 3, "prepped")

def prep2():
    """not filmed: open the saved project again, at the Action Editor"""
    menu((162,104), [(179,127)], 5)
    field(535,275, "Work:"); field(500,386, "prize"); wait(8)
    amiga("6", 10)

def prep3():
    """not filmed: back to the Project Editor, with the same subproject"""
    menu((127,104), [(137,119)], 8)
    click(437,186, 5); field(500,385, "proof"); wait(8, "opened")
    click(117,450, 4, "allcells")

def prep4():
    """not filmed: from the Stage Editor to the Action Editor, for a light that is still at nought"""
    menu((127,104), [(137,161)], 9, "action")

def apply():
    """not filmed: the saved project's own light, moved and set to cast shadows"""
    from PIL import Image
    click(934,475, 4, "scrolled"); click(296,365, 5, "posn")
    field(575,283, "-80"); field(575,298, "-340"); field(575,313, "300"); click(427,401, 4, "posnok")
    click(296,354, 5, "actor")
    ref = next(e["f"] for e in json.load(open(J + "/take/light.json")) if e.get("tag") == "lightreq")
    t = Image.open(J + "/take/" + ref).convert("RGB").crop((330,333,420,343))
    def find():
        f = grab(); im = Image.open(J + "/take/" + f).convert("RGB")
        rows = [t.crop((0,j,90,j+1)).tobytes() for j in range(10)]
        data = [im.crop((0,y,1024,y+1)).tobytes() for y in range(768)]
        for y in range(758):
            i = data[y].find(rows[0])
            if i >= 0 and all(rows[j] in data[y+j] for j in range(1,10)): return i // 3, y, im
        raise SystemExit("no Light Source Info in " + f)
    X, Y, a = find()
    click(X-22, Y+7, 2, "ticked")
    b = find()[2]
    box = (X-40, Y-4, X-6, Y+12)
    if a.crop(box).tobytes() == b.crop(box).tobytes(): raise SystemExit("Cast Shadows did not change")
    b.crop((X-60, Y-90, X+200, Y+90)).resize((780,540)).save(J + "/amiga/shots/ticked.png")
    click(X+95, Y+85, 5, "actorok")
    amiga("s", 5, "saved")

PARTS = {k: v for k, v in dict(globals()).items() if k in ("boot","project","post","knob","paint","ground","save","stage","light","sky","sub","render","show","stage","light","prep","sun","prep2","prep3","prep4","apply")}
