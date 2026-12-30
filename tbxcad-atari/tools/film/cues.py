exec(open(W / 'scripts/lib.py').read())
def c03(): s.wait(1.2); s.move(320, 290, 1.0); s.wait(2.2); s.move(330, 262, 0.6); s.wait(0.6); s.click(); s.wait(1.0)
def c04():
    s.wait(3.0); s.move(90, 45, 0.7); s.move(90, 8, 0.25); s.wait(1.6); s.move(80, 47, 0.6); s.wait(0.6); s.click()
    s.wait(4.0); s.move(350, 300, 0.8); s.wait(0.6); s.click(); s.wait(1.0)
def c05():
    s.wait(0.6); tool(79, 'display', 400, 1.6); tool(47, 'setup', 260, 1.2); pick(1, 1.6); pick(2, 1.4); pick(0, 0.8)
def c06(): tool(31, 'setup', 260, 0.9); pick(7, 1.0); s.enter('3', 14); s.wait(0.8); park(0, 40)
def c07():
    tool(95, wait=1.0); pick(2); s.wait(0.6); at(-160, 0, wait=0.8); s.enter('72.8', 22); s.wait(1.5)
    pick(2); at(-160, 0, wait=0.5); s.enter('40', 22); s.wait(1.2); pick(0)
def c08():
    tool(31, wait=1.0); pick(2, 1.0)
    for i, p in enumerate(OUT):
        at(*p, sec=0.6, wait=0.5)
    s.wait(0.6); s.click(3); s.wait(1.2); pick(0)
def c09(): s.wait(0.3); redraw(); park(60, 90)
def c10():
    s.wait(1.0); tool(143, wait=1.2)
    at(100, 20, sec=0.9, wait=1.2); at(220, 0, sec=0.9, wait=1.0); s.wait(0.5); s.enter('12', 22); s.wait(1.5); s.click(3); s.wait(1.2)
def c11():
    extras(143, 1.2); redraw(); s.wait(1.0); tool(143, wait=0.9)
    fil((220, 0), (100, 20), '12', sec=0.8); s.wait(1.2)
def c12():
    for a, b, r in FIL[1:]: fil(a, b, r)
    s.click(3); s.wait(0.6); redraw(); park(60, 90)
def c13():
    tool(31, 'setup', 260, 0.9); pick(7, 0.9); s.enter('1', 14); s.wait(0.6)
    tool(203, wait=1.0); pick(3, 0.8); s.enter('8', 14); s.wait(0.8)
def c14():
    pick(1); capwin(0.6); window((-250, 90), (240, -100)); s.wait(3); wait_popup(); s.wait(1.0); pick(0, 1.0)
def c15():
    tool(187, wait=2.5); s.move(351, 239, 0.9); s.wait(0.7); s.click(); s.wait(2.0)
    hdim((-50, -40), (220, 0), (80, -140), sec=0.8); s.wait(0.8); vdim((200, -20), (190, -90), (260, -60)); s.wait(0.8)
    diam((-160, 70), (-210, 100), (-250, 120)); s.wait(0.8)
def c16():
    dimexit(); tool(111, 'extras', 340, 1.2); pick(4, 1.0); at(160, -60, sec=0.8, wait=1.0); at(180, -60, sec=0.8, wait=3.5); s.click(3); s.wait(1.0); x, y, sc = find(); sc < 0.1 and pick(0)
def c17():
    tool(171, wait=0.9); pick(7); s.enter('20', 14); s.wait(0.6); pick(1); at(-150, 115, wait=0.8)
    s.type('BLANKET CHEST KEY', 11); s.wait(0.4); s.key('Return'); s.wait(0.8); s.click(3); s.wait(0.8); pick(0)
def c18():
    s.wait(0.8); tool(47, 'display', 400, 0.8); redraw(); s.wait(1.5); tool(63, 'display', 400, 0.8); redraw(); s.wait(3.0)
    tool(47, 'display', 400, 0.8); tool(63, 'display', 400, 0.8); redraw(); park(300, -170)
def c19(): s.wait(1.0); park(290, -175, 1.0); s.wait(2.0)
