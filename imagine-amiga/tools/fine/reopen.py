# reopen.py : open every finished file in a fresh session, picture it, save what was read as Results:re/NAME
exec(open(__file__.replace("reopen","drv")).read())
names = sorted(f for f in os.listdir(R + "/fine") if f.endswith((".iob", ".dxf")))
for n in names:
    out = n if n.endswith(".iob") else n + ".iob"
    if os.path.exists(f"{R}/re/{out}"): continue
    t = time.time(); clear()
    if n.endswith(".iob"):
        d("amiga:l"); wait(2); filereq(n, "Results:fine")
    else:
        menu(297, 324, 320, 2); filereq(n, "Results:fine"); click("438,390", 4, 3); click("398,160", 3, 2)
    pickall(); shot("o-" + n)
    d("amiga:s"); wait(2); filereq(out, "Results:re")
    ok = os.path.exists(f"{R}/re/{out}")
    print("OPENED", n, ok, int(time.time() - t), flush=True)
    if not ok: shot("fail-" + n); sys.exit("stopped at " + n)
print("ALL", len(names))
