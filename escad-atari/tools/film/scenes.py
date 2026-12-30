# the scenes, in order; each is what the hand does during one line of script.txt. at(S) waits for the S-th second of the line
@scene
def s02a(): at(5); h.move(300, 330); at(7.6); h.click(480, 280); h.wait(1)
@scene
def s02b(): at(.3); h.click(420, 250); at(3); h.click(250, 120); at(7); h.click(200, 300, 3); h.wait(.4); h.click(200, 300, 3)
@scene
def s02c(): at(.2); h.key(';'); at(4.2); h.type('axis on', .1); at(6.6); h.key('Return'); h.wait(1)
@scene
def s02d(): at(1.6); h.click(317, 176); at(3); h.click(X0, Y0); at(4.6); menu('SCR', 120); h.wait(1)
@scene
def s03a(): at(1); pt(0, 0); at(3.6); menu('ELEMENTE', 41, 0, .9); h.wait(1)
@scene
def s03b(): at(3.2); value('25'); h.wait(1.3)
@scene
def s03c(): pt(0, 0); at(1.8); h.key('k'); at(3.8); value('15'); h.wait(1.3)
@scene
def s04a(): at(2.6); h.move(*P(13, 5)); h.move(*P(13, -5), .9); h.move(*P(14, 4), .9)
@scene
def s04b(): at(.3); pt(12, 3.5); at(3.2); h.key('6'); h.wait(1.2); at(4.7); pt(12, -3.5); h.wait(.4); h.key('6'); h.wait(1.3)
@scene
def s04c(): at(.2); pt(12.5, 0); at(1.8); menu('CHANGE', 153, 40, .9); h.wait(1.3); pt(12.5, -1); menu('CHANGE', 153, 40); h.wait(1.3)
@scene
def s05a(): at(1.4); h.move(*P(16, -8)); at(3.8); pt(12, -3.5)
@scene
def s05b(): at(.2); pt(50, -3.5); at(2.2); pt(50, -17)
@scene
def s05c(): at(.1); pt(56, -17); at(1.3); pt(56, -9)
@scene
def s05d(): pt(60, -9, .2); pt(60, -17, .2); pt(66, -17, .2); pt(66, -3.5, .2)
@scene
def s05e(): pt(70, -3.5, .2); pt(70, 3.5, .2); pt(12, 3.5)
@scene
def s05f(): at(1.7); menu('ELEMENTE', 25, 0, .6); h.wait(1.5); h.move(300, 300)
def dimh(x, y): pt(0, 0, .15); pt(x, y, .15); pt(x, -32, .15); menu('SCR', 264, 40, .3); skip()
def dimv(x, y, out=74): pt(0, 0, .15); pt(x, y, .15); pt(out, y, .3); menu('SCR', 280, 40, .3); skip()
@scene
def s06a(): at(2.4); pt(0, 0); at(4); pt(50, -17); at(5.2); pt(50, -32)
@scene
def s06b(): at(1.2); menu('SCR', 264, 40, 1.4)
@scene
def s06c(): h.wait(.5); skip(cut=False)
@scene
def s06d(): h.quick = .7; at(1.4); dimh(56, -17); dimh(60, -17)
@scene
def s06e(): dimh(66, -17); dimh(70, -3.5); h.quick = 1
@scene
def s06f(): dimv(66, -17)
@scene
def s06g(): h.quick = .8; dimv(70, 3.5); h.wait(1.2); pt(0, 0, .5); pt(70, -3.5, .6); pt(76, -3.5, .8); menu('SCR', 280, 40, .4); skip(); h.quick = 1
@scene
def s07a(): at(2.2); menu('SCR', 168, 20, 1); h.wait(1.2); at(5.6); value('4'); h.wait(.8)
@scene
def s07b(): pt(-12, 15.5); menu('ELEMENTE', 73); h.wait(1.3); value('PUMP HOUSE KEY'); skip()
@scene
def s07c(): pt(-12, -27); menu('ELEMENTE', 73); h.wait(1.3); value('STEEL 3 MM'); skip()
@scene
def s08a(): menu('ESCAD', 73); h.wait(2.2); h.shot('save'); value('KEY'); skip(); h.move(300, 330); h.wait(1)
# ---- the wire file, loading it back, and filling it
EDGES = [(31, -3.5), (50, -10), (53, -17), (56, -13), (58, -9), (60, -13), (63, -17), (66, -10), (68, -3.5), (70, 0), (41, 3.5), (0, 12.5)]
@scene
def s09a(): at(6); pt(*EDGES[0], .2)
@scene
def s09b(): h.quick = .8; [pt(x, y, .25) for x, y in EDGES[1:9]]
@scene
def s09c(): [pt(x, y, .25) for x, y in EDGES[9:]]; h.quick = 1
@scene
def s09d(): h.key(';'); h.wait(1); h.type('dat/key', .12); h.wait(.4); h.key('Return'); h.wait(1)
@scene
def s09e(): at(4); h.click(359, 226); at(7.6); h.click(356, 225); h.wait(1.5); h.click(271, 235); h.wait(1.8); h.click(271, 226); h.wait(2)      # Anfahr: Nein; Kreisbogen: CCW; Abfahr: Ja; Datei-Ende: Ja
@scene
def s10a(): menu('ESCAD', 25); h.wait(1.6); h.key('Escape'); h.type('KEY.MOD', .12); h.wait(.6); h.key('Return'); h.wait(3.4)  # LADEN
@scene
def s10b(): h.wait(.3); menu('SCR', 60, 40, 1); h.wait(3)      # ZOOM Out: LADEN cuts the title off
@scene
def s10c(): at(1.6); h.click(300, 163); at(3.4); cmd('fill', 1.2); h.wait(2.5)
@scene
def s11a(): h.wait(1)
