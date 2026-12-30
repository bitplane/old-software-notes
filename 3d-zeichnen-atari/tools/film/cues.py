exec(open(W / 'scripts/lib.py').read())
def park(x=585, y=335, sec=0.7): s.move(x, y, sec)
def c02():
    for p, t in (((95,110),1.6), ((480,110),1.0), ((480,310),1.6), ((150,310),2.0)): s.move(*p, 0.9); s.wait(t)
def c03():
    s.wait(0.5); s.move(100, 129, 1.2); s.wait(0.8); s.click(1,14); s.wait(1.6); s.click(3,14); s.wait(2.4)
    s.move(322, 129, 1.0); s.wait(0.8); s.click(1,14); s.wait(2.0); cur[:] = F[0]; plus(); s.wait(1.0)
def c04():
    for p in F[1:]: point(p, look=0.4, after=0.8, sec=0.7)
    s.wait(0.6); star(); s.wait(0.6)
def c05():
    s.wait(0.6); line(R, look=0.3, after=0.7)
def c06(): line(SHORE, look=0.3, after=0.7)
def c07():
    line(DOCK, end=False, look=0.25, after=0.6); raise_(5, 8, 0.8); s.wait(1.0)
def c08():
    line(HOUSE, end=False); raise_(5, 22, 0.3); s.wait(0.5)
def c09():
    for q in ROOF: line(q)
def c10():
    line(LEDGE, look=0.15, after=0.45, sec=0.55)
def c11():
    k("C", 2.0); files(47, "ROWHOME.CRD", 1.0, 12)
def c12(): s.wait(0.5); opt(127, 1.0); park(); k("C", 1.0)
def c13():
    s.wait(1.2); s.menu("turn", 320, 95); s.wait(1.2); opt(47, 0.8); park(); k("C", 0.8); k("6", 1.0)
def c14():
    s.wait(0.5); s.menu("move", 250, 31); s.wait(1.0); park(); k("C", 0.8); k("X", 1.0, 3); k("y", 0.9, 4); k("z", 1.0)
def c15():
    opt(79, 1.0); park(); k("C", 0.8); k("x", 1.0); k("y", 0.9, 5); k("z", 1.0, 2)
def c16():
    s.wait(1.0); s.menu("turn", 320, 175); s.wait(1.2); park(); k("C", 1.0)
def c17(): s.wait(2.2); k("x", 1.0)
def c18(): s.wait(0.6); k("x", 1.6, 2)
def c19(): s.wait(0.6); k("X", 0.9, 6)
def c20():
    s.wait(0.3); k("x", 0.9, 3); files(159, "BOAT.PO", 0.8, 9); park(); k("C", 1.0)
def c21():
    s.wait(1.0); k("y", 1.3, 6)
def c22():
    opt(31, 0.8); park(); k("C", 0.6); k("4", 1.4, 2); opt(63, 0.8); park(); k("C", 0.6); k("x", 1.2, 3); k("C", 2.5)
def c22b(): s.wait(1.0)
def c23(): s.wait(0.3); files(143, "BOAT.PO", 0.6, 9); park(); k("C", 1.0)
def c24():
    s.wait(0.8); park(); k("Z", 1.0, 5); s.menu("turn", 320, 31); s.wait(0.8); park(); k("C", 0.6); k("2", 1.3, 2); k("y", 1.3, 2); k("C", 2.8)
def c25():
    s.wait(0.6); files(143, "BOAT.PO", 0.6, 9); park(600, 385, 0.6); k("C", 3.0)
