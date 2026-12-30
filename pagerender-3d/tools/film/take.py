# take.py DISPLAY PART : the recording, in three parts run one after another on one freshly started emulator
exec(open(__file__.rsplit('/',1)[0]+'/am.py').read())
exec(open(__file__.rsplit('/',1)[0]+'/proj.py').read())
part = sys.argv[2]; r = Film("take_" + part); t0 = time.time()
def say(n): r.cue(n); print(n, round(time.time() - t0), flush=True); r.done()

if part == "p":
    ready(r); r.park(); nap(3)
    for c in ("load Page3D:urn", "paint bg 465", "distopp 20", "move obs to 45 45 115"): r.line(c, quiet=6, limit=60)
    r.click((415, 662), quiet=3, limit=30); r.shot("p_end")
elif part == "a":
    ready(r); r.park(); nap(2)
    say("intro"); r.plate(); r.sprite(); r.plate(); r.glide((300, 300)); r.glide((700, 250))
    say("want"); r.glide((508, 560)); r.glide((508, 200))
    say("page"); r.glide((270, 522)); r.glide((748, 522)); r.glide((508, 160)); r.glide((300, 676)); r.glide((760, 700))
    say("menu"); r.menu([(500,52),(522,52),(522,87),(760,87),(760,115)], quiet=3); r.pos = (986, 726)
    # the crosshair appears where the menu was let go
    r.arrive((700, 420))
    P = [(516,622),(632,622),(632,594),(576,570),(550,330),(576,296),(682,240),(704,168),(674,168),(646,212),(516,230)]
    groups = {0: "side", 2: "post", 5: "flare", 7: "rim", 10: "floor"}
    for i, p in enumerate(P + [P[0]]):
        if i in groups: say(groups[i])
        r.dot(p)
    r.plate(hold=1.5)
    say("sides"); r.walk((545, 700)); r.press(1); r.add(click=1); nap(1); r.park(); r.watch(4, 40); r.typ("12")
    say("stands"); r.enter(quiet=8, limit=120); r.sprite((250, 200)); r.plate()
elif part == "b":
    say("middle"); r.line("move to 0 0 0", quiet=6, limit=60)
    say("upright"); r.line("rotate z -45", quiet=6, limit=60); r.line("rotate y 35.264", quiet=6, limit=60)
    say("full"); r.line("stretch xyz 5", quiet=7, limit=60)
    say("back"); r.line("distopp 20", quiet=7, limit=60)
    say("grey"); r.line("paint ddd", quiet=7, limit=60); r.line("paint bg 465", quiet=7, limit=60)
    say("brush"); r.sprite((250, 200)); r.click((415, 662), quiet=3, limit=30); r.plate()
    say("sliders")
    for a, b in (((188,665),(160,665)), ((188,689),(145,689)), ((188,713),(129,713))):
        r.arrive(a); x("mousedown", 1); nap(1.2); r.walk(b, 8); nap(1); x("mouseup", 1); r.add(click=0); nap(1.5); r.plate(own=True, at=list(b)); r.park(); r.watch(2, 20)
    say("stool"); r.line("move obs to 45 45 115", quiet=7, limit=60)
    say("pick"); r.click((398, 715), quiet=3, limit=30)
    for k, n in enumerate(range(10, 121, 10)):
        if k == 2: say("slices")
        r.click(proj(cen(n)), quiet=1.5, limit=30)
    r.watch(3, 20)
elif part == "c":
    say("top"); r.click((321, 680), quiet=3, limit=30); r.line("move obs to 1 1 150", quiet=7, limit=60)
    say("wire"); r.line("move obs to 75 75 75", quiet=6, limit=60); r.line("dmode wire", quiet=7, limit=60)
    say("solid"); r.line("dmode fill", quiet=7, limit=60)
    say("ray"); r.typ("ray"); r.key("Return"); r.add(enter=True); nap(4)
    t = time.time(); r.plate(ray=0)
    say("tracing")
    while r.busy() and time.time() - t < 900:
        nap(4); r.plate(ray=round(time.time() - t))
    print("ray done", round(time.time() - t), flush=True); nap(3)
    say("done"); r.plate(hold=1); r.sprite((250, 200)); r.plate(); r.glide((508, 250)); r.glide((420, 420))
elif part == "d":
    say("save"); r.line("save work as Page3D:urn", quiet=6, limit=60)
    say("pic"); r.line("save iff as Page3D:urnpic", quiet=8, limit=90)
    say("end"); r.plate(); r.glide((760, 620))
elif part == "e":
    r.line("anim Page3D:urn.anim", quiet=5, limit=60)
    for i in range(3):
        r.line("rotate x 10", quiet=8, limit=90); r.line("save anim", quiet=8, limit=90)
    r.line("anim off", quiet=6, limit=60); r.shot("e_end")
elif part == "f":
    ready(r); r.park(); nap(3)
    r.line("load Page3D:urn", quiet=6, limit=60); r.line("distopp 20", quiet=6, limit=60); r.shot("reopened")
    r.line("save iff as Page3D:urnopen", quiet=8, limit=90)
r.done(); print("part", part, "done", round(time.time() - t0), flush=True)
