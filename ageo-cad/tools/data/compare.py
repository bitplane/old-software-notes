import sys, glob, os, struct
sys.path.insert(0, sys.argv[1]); from taq import read_taq, read_bin
F = sys.argv[2]; bad = []; done = set()
def pts(*p): return [tuple(float(v) for v in q) for q in p]
base = (60,60,20)
def chk(n, points=None, extra=None, **head):
    i, p = read_taq(f"{F}/{n}.Taq"); done.add(n)
    if points is not None and p != pts(*points): bad.append((n, "points", p))
    got = [(k, v if k == "marker" else (v["name"], v["ground"], [(s["depth_cm"], s["description"]) for s in v["samples"]])) for _, k, v in i["extra"]]
    if extra is not None and got != extra: bad.append((n, "extra", got))
    for k, v in head.items():
        if i[k] != v: bad.append((n, k, i[k]))
    if i["unread"]: bad.append((n, "unread", i["unread"]))
chk("empty", [], [])
for n, p in dict([("point-base",base),("point-x",(120,60,20)),("point-y",(60,120,20)),("point-z",(60,60,21)),("point-z0",(60,60,0)),
    ("point-z-decimal",(60,60,20.5)),("point-z-5000",(60,60,200)),("point-z-negative",(60,60,-1)),("point-far",(399,298,20)),
    ("point-moved",(120,120,20)),("point-edited",(60,60,35)),("point-erased",base),("points-undo",base),("colour-points-red",base)]).items():
    chk(n, [p], [], max_height=200, min_height=0)
chk("point-z-negative-min", [(60,60,-5)], min_height=-100)
chk("points-two", [base,(120,60,40)]); chk("points-two-reversed", [(120,60,40),base]); chk("points-all-erased", [])
Y=[24,52,78,106,132,160,186,214,240,268]
M=[(18*(k+1), Y[j], 10+((k*7+j*11)%90)) for j in range(10) for k in range(20)]
chk("many-100", M[:100], [], max_points=300); chk("many-200", M, [], max_points=300)
def mk(name): return ("marker", name)
for n, name, x, y in [("marker-base","Marco #1",60,60),("marker-x","Marco #1",120,60),("marker-name","Station A",60,60),
    ("marker-name-long","ABCDEFGHIJKL",60,60),("marker-name-empty","",60,60),("marker-moved","Station A",120,120),("marker-erased","B",120,60)]:
    chk(n, [(x,y,0)], [mk(name)])
chk("markers-two", [(60,60,0),(120,60,0)], [mk("A"), mk("B")])
chk("marker-then-point", [(60,60,0),(120,60,20)], [mk("A")]); chk("point-then-marker", [(120,60,20),(60,60,0)], [mk("A")])
H=(240,180,0); S=(150,"Sand")
def dh(name, ground, *s): return ("drill hole", (name, float(ground), list(s)))
for n, e in [("drill-nosample",dh("S-00",0)),("drill-base",dh("S-00",0,S)),("drill-depth",dh("S-00",0,(250,"Sand"))),
    ("drill-description",dh("S-00",0,(150,"Clay"))),("drill-name",dh("BH-7",0,S)),("drill-two-samples",dh("S-00",0,S,(300,"Clay"))),
    ("drill-three-samples",dh("S-00",0,S,(300,"Clay"),(450,"Rock"))),("drill-type",dh("S-00",0,S)),("drill-weathering",dh("S-00",0,S))]:
    chk(n, [H], [e])
chk("drill-cota", [(240,180,12)], [dh("S-00",12,S)])
chk("drills-two", [H,(120,90,0)], [dh("S-00",0,S), dh("S-01",0,(200,"Peat"))])
chk("set-surveyby", [base], survey_by="Surveyor"); chk("set-comment", [base], comment="Test comment")
chk("set-comment-long", [base], comment="0123456789 abcdefghijklmnopqrstuvwxyz ABCDEFGHIJKLMNOPQRSTUVWXYZ 0123456789")
for n, k, v in [("set-begin-x","begin_x",100),("set-begin-y","begin_y",50),("set-dist-x","dist_x",800),("set-dist-y","dist_y",600),
    ("set-cols","cols",20),("set-rows","rows",15),("set-max-height","max_height",500),("set-min-height","min_height",-100),
    ("set-max-points","max_points",300),("set-scale","scale","500"),("set-scale-decimal","scale","1.5"),("set-units","units",2),
    ("set-show","show",2),("set-show-2","show",3)]:
    chk(n, [base], **{k: v})
chk("empty-after-settings", [], units=1, show=1, cols=40, rows=30)
chk("begin-x-point", [base,(60,120,30)], begin_x=100); chk("begin-negative-point", [base], begin_x=-100, begin_y=-50)
chk("scale-150-point", [(280,60,25)], scale="150", dist_x=400)
chk("background-map", [base], flag=-1, image="Results:scan.iff", scale=".0005")
chk("everything", [(60,60,20),(330,60,40),(180,150,150),(60,240,30),(330,240,20),(120,120,75.5),(150,60,0),(270,180,0),(240,120,65.5),(120,210,28.5)],
    [mk("Station A"), mk("BM 1"), dh("S-01",65.5,(150,"Sand"),(420,"Blue clay")), dh("S-02",28.5,(200,"Rock"))],
    place="Test hill", survey_by="Surveyor", comment="A bit of everything", max_points=100, max_height=160)
have = {os.path.basename(f)[:-4] for f in glob.glob(F + "/*.Taq")}
print("checked", len(done), "of", len(have), "unchecked", sorted(have - done))
print("differences", len(bad)); [print(" ", b) for b in bad[:12]]
for f in sorted(glob.glob(F + "/*.bin")):
    n = os.path.basename(f)[:-4]; i, p = read_taq(f"{F}/{n}.Taq"); c, r = i["cols"], i["rows"]
    g = read_bin(f, c, r); v = [x for row in g for x in row]
    L = open(f[:-4] + ".asc").read().split("\n")
    a = [l.split(",") for l in L if l]
    mism = sum(1 for k, row in enumerate(a[:-1]) for col in range(1, c) if abs(float(row[col-1]) - g[11+k][col]) >= 1.01)
    odd = [(j, k) for j in range(r) for k in range(c) if j == 0 and k < 5 and abs(g[j][k] - g[j][8]) > 30]
    print(f"{n}.bin {c}x{r} min {min(v)} max {max(v)} asc lines {len(a)} mismatches {mism} odd-row0 {[(k, g[0][k]) for _, k in odd]}")
