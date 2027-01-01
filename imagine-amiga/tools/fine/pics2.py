# pics2.py : open the attribute and texture files again and picture the Attributes requester (the wireframe cannot show them)
exec(open(__file__.replace("pics2","drv")).read())
L = [("color","color"),("reflect","reflect"),("filter","filter"),("specular","specular"),("hardness","hardness"),("roughness","roughness"),
     ("shininess","shine"),("brightness","bright"),("refr-fog",None),("phong-off",None),("light",None),("quickedges",None),("boundingbox",None),
     ("name",None),("name-long",None),("name-empty",None),("tex-checks","T"),("tex-checks-size10","T"),("tex-checks-red","T"),("tex-checks-mix","T"),("tex-two",None)]
for n, box in L:
    f = f"plane-{n}.iob"
    if os.path.exists(f"{W}/shots/a-{f}.png"): continue
    clear(); d("amiga:l"); wait(2); filereq(f, "Results:fine"); pickall(); attrib()
    if box == "T": click("564,347"); click("474,362", 3, 2); shot("a-" + f); click("805,481", 2, 2)
    else:
        if box: click(BOX[box])
        shot("a-" + f)
    click("737,483", 2.5, 2); print("PIC", f, flush=True)
