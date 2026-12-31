#!/usr/bin/env python3
"""gen.py OUTDIR : writes the MiniPascal source of every test drawing (Mac text, CR line ends)."""
import sys, os
D = {}
# colours, patterns and text settings stay set from one drawing to the next, so each source sets them first
PRE = """NameClass('None');
PenSize(1);
PenPat(2);
FillPat(1);
FillFore(0,0,0);
FillBack(65535,65535,65535);
PenFore(0,0,0);
PenBack(65535,65535,65535);
ArrowHead(0);
OpenPoly;
Smooth(0);
TextFont(3);
TextSize(12);
TextFace([]);
TextFlip(0);
TextRotate(#0);
TextSpace(2);
TextJust(1);
"""
def d(n, s): D[n] = s.strip("\n")
R = "Rect(-2\",1\",2\",-1\");"
L = "MoveTo(-2\",-1\");\nLineTo(2\",1\");"
A0 = "#%d° 0' 0\""
def ang(a): return "#%d° 0' 0\"" % a
def txt(s, pre="", at='-2",1/2"'): return pre + "TextOrigin(%s);\nBeginText;\n'%s'\nEndText;" % (at, s)
def proc(body): return body                                        # single statements work without a PROCEDURE round them

d("empty", "")
d("locus", 'Locus(1",1/2");')
d("line", L)
d("line-reversed", 'MoveTo(2",1");\nLineTo(-2",-1");')
for w in (0, 2, 4, 10, 72): d("line-pen%d" % w, "PenSize(%d);\n%s" % (w, L))
for p in (0, 1, 5, 36): d("line-pat%d" % p, "PenPat(%d);\n%s" % (p, L))
for p in (1, 2, 3, 4, 5, 6): d("line-dash%d" % p, "PenPat(-%d);\n%s" % (p, L))
for a in range(1, 7): d("line-arrow%d" % a, "ArrowHead(%d);\n%s" % (a, L))
for n, c in (("red", "65535,0,0"), ("green", "0,65535,0"), ("blue", "0,0,65535"), ("grey", "32768,32768,32768"), ("odd-colour", "4660,22136,39612")):
    d("line-" + n, "PenFore(%s);\n%s" % (c, L))
d("line-penback-red", "PenPat(5);\nPenBack(65535,0,0);\n" + L)
d("rect", R)
for p in (0, 2, 5, 13, 36): d("rect-fill%d" % p, "FillPat(%d);\n%s" % (p, R))
d("rect-fillfore-red", "FillPat(13);\nFillFore(65535,0,0);\n" + R)
d("rect-fillback-yellow", "FillPat(13);\nFillBack(65535,65535,0);\n" + R)
d("rect-all-colours", "FillPat(13);\nFillFore(65535,0,0);\nFillBack(65535,65535,0);\nPenFore(0,0,65535);\nPenBack(0,65535,0);\n" + R)
d("rect-small", 'Rect(0",1/64",1/64",0");')
d("rect-large", 'Rect(-1000",500",1000",-500");')
d("rect-fraction", 'Rect(-1 1/3",3/7",1 1/3",-3/7");')
d("rect-corners-swapped", 'Rect(2",-1",-2",1");')
d("rrect-half", 'RRect(-2",1",2",-1",1/2",1/2");')
d("rrect-unequal", 'RRect(-2",1",2",-1",1",1/2");')
d("oval", 'Oval(-1",1",1",-1");')
d("oval-ellipse", 'Oval(-2",1",2",-1");')
for n, b, s in (("arc-0-90", 0, 90), ("arc-30-120", 30, 120), ("arc-300-120", 300, 120), ("arc-90-neg90", 90, -90), ("arc-0-360", 0, 360)):
    d(n, 'Arc(-1",1",1",-1",%s,%s);' % (ang(b), ang(s)))
d("arc-ellipse", 'Arc(-2",1",2",-1",%s,%s);' % (ang(30), ang(120)))
d("arc-minutes", 'Arc(-1",1",1",-1",#10° 20\' 30",#45° 15\' 45");')
P = 'Poly(\n-2",-1",\n0",1",\n2",-1",\n1",-1 1/2"\n);'
d("poly-open", "OpenPoly;\n" + P)
d("poly-closed", "ClosePoly;\n" + P)
d("poly-closed-fill13", "ClosePoly;\nFillPat(13);\n" + P)
for i, n in ((1, "bezier"), (2, "cubic")):
    d("poly-open-" + n, "OpenPoly;\nSmooth(%d);\n%s" % (i, P)); d("poly-closed-" + n, "ClosePoly;\nSmooth(%d);\n%s" % (i, P))
d("rect-clipped-by-oval", proc('Rect(-2",1",2",-1");\nOval(-1/2",1/2",1/2",-1/2");\nSelectAll;\nDoMenu(MClipSurf,NoKey);'))
# text
d("text", txt("Text A"))
for s in (9, 24, 72): d("text-size%d" % s, txt("Text A", "TextSize(%d);\n" % s))
for n, f in (("geneva", 3), ("monaco", 4), ("chicago", 0), ("times", 20), ("helvetica", 21)): d("text-font-" + n, txt("Text A", "TextFont(%d);\n" % f))
for f in ("Bold", "Italic", "Underline", "Outline", "Shadow"): d("text-" + f.lower(), txt("Text A", "TextFace([%s]);\n" % f))
d("text-bold-italic", txt("Text A", "TextFace([Bold,Italic]);\n"))
for j, n in ((1, "left"), (2, "centre"), (3, "right")): d("text-just-" + n, txt("Text A\rSecond line", "TextJust(%d);\n" % j))
for r in (90, 270): d("text-rot%d" % r, txt("Text A", "TextRotate(#%d);\n" % r))
for f in (1, 2): d("text-flip%d" % f, txt("Text A", "TextFlip(%d);\n" % f))
for f in (3, 4): d("text-space%d" % f, txt("Text A\rSecond line", "TextSpace(%d);\n" % f))
d("text-accents", txt("Ä é ñ ø ß ç π ° ™ £"))
d("text-quote", txt("It''s 6"))
d("text-long", txt("The quick brown fox jumps over the lazy dog. " * 5))
d("text-colour", txt("Text A", "PenFore(0,0,65535);\n"))
# groups, names, classes, order, edits
S1, S2 = 'Rect(-2",1",-1",0");', 'Rect(1",1",2",0");'
d("two-rects", S1 + "\n" + S2)
d("group", "BeginGroup;\n%s\n%s\nEndGroup;" % (S1, S2))
d("group-nested", "BeginGroup;\n%s\nBeginGroup;\n%s\nOval(1\",0\",2\",-1\");\nEndGroup;\nEndGroup;" % (S1, S2))
d("rect-named", "NameObject('PLATE');\n" + R)
d("rect-class", "NameClass('PARTS');\n" + R)
d("rect-class-hidden", proc("NameClass('PARTS');\n%s\nHideClass('PARTS');" % R))
d("rect-class-nofill", proc("NameClass('PARTS');\nFillPat(13);\n%s\nNFillClass('PARTS');" % R))
d("two-classes", "NameClass('PARTS');\n%s\nNameClass('NOTES');\n%s" % (S1, S2))
TEN = "FillPat(13);\n" + "\n".join("NameClass('C%d');\nRect(%s\",1\",%s\",-1\");" % (i, i/2 - 2.5, i/2 - 2.25) for i in range(1, 9))
d("classes-eight", TEN)
for n, w, l in (("hidden25", "HideClass", (2, 5)), ("hidden-all", "HideClass", range(1, 9)), ("hidden1", "HideClass", (1,)), ("nofill25", "NFillClass", (2, 5)), ("nofill-all", "NFillClass", range(1, 9))):
    d("classes-eight-" + n, TEN + "\n" + "\n".join("%s('C%d');" % (w, i) for i in l))
d("classes-eight-dim-hidden", TEN + "\nHideClass('Dimension');")
d("rect-locked", proc(R + "\nSelectAll;\nLckObjs;"))
O = 'FillPat(13);\nRect(-2",1",1",-1");\nFillPat(5);\nOval(-1",1",2",-1");'
d("order", O)
d("order-first-front", proc("NameObject('ONE');\n" + O + "\nDSelectAll;\nSelectObj(Name:'ONE');\nMoveFront;"))
d("rect-moved", proc(R + "\nSelectAll;\nMoveObjs(1\",1/2\",FALSE,FALSE);"))
d("rect-rot90", proc(R + "\nSelectAll;\nRotate(#90);"))
d("rect-rot45", proc(R + "\nSelectAll;\nRotate(#45);"))
d("poly-fliphor", proc(P + "\nSelectAll;\nFlipHor;"))
d("poly-flipver", proc(P + "\nSelectAll;\nFlipVer;"))
d("rect-scaled", proc(R + "\nSelectAll;\nScale(1/2,2);"))
d("rect-duplicated", proc(R + "\nSelectAll;\nDuplicate(1/2\",1/2\");"))
d("two-rects-one-deleted", proc("NameObject('ONE');\n" + S1 + "\n" + S2 + "\nDSelectAll;\nSelectObj(Name:'ONE');\nDeleteObjs;"))
d("line-rot30", proc(L + "\nSelectAll;\nRotate(#30);"))
# layers
def lay(n, s, scale="1", mode="ShowLayer;", extra=""): return "Layer('%s');\nSetScale(%s);\n%s\n%s%s" % (n, scale, mode, extra, s)
d("layers", lay("Untitled", S1) + "\n" + lay("PARTS", S2))
d("layers-hidden", lay("Untitled", S1, mode="HideLayer;") + "\n" + lay("PARTS", S2))
d("layers-grey", lay("Untitled", S1, mode="GrayLayer;") + "\n" + lay("PARTS", S2))
d("layers-scale2", lay("Untitled", S1) + "\n" + lay("PARTS", S2, "2"))
d("two-layers-two-colours", lay("Untitled", S1) + "\n" + lay("PARTS", S2, extra="FillFore(65535,0,0);\nFillBack(65535,65535,0);\nPenFore(0,0,65535);\nPenBack(0,65535,0);\n"))
d("layers-mode9", lay("Untitled", S1) + "\n" + lay("PARTS", S2, extra="CopyMode(9);\n"))
d("layers-three", lay("Untitled", S1) + "\n" + lay("PARTS", S2) + "\n" + lay("Empty one", ""))
d("scale-1to2", "SetScale(2);\n" + R)
d("scale-1to48", "SetScale(48);\nRect(-8',4',8',-4');")
d("scale-2to1", "SetScale(0.5);\n" + R)
# page
d("units-mm", "Units(2,100);\nRect(-50.80mm,25.40mm,50.80mm,-25.40mm);")
for u in (3, 4, 5): d("units-type%d" % u, "Units(%d,100);\n%s" % (u, R))
d("units-1-64", "Units(1,64);\n" + R)
d("origin-moved", 'SetOrigin(-1",-1/2");\n' + R)
d("page-2x3", "DrwSize(2,3);\n" + R)
d("grid-1in", 'GridLines(1");\nPenGrid(1/8");\nDoubLines(1/2");\n' + R)
d("snap-off", "Snap(FALSE,FALSE,FALSE);\n" + R)
# symbols
SY = "BeginSym('BOLT');\nBeginGroup;\nRect(-1/2\",1/4\",1/2\",-1/4\");\nMoveTo(-1/2\",0\");\nLineTo(1\",0\");\nEndGroup;\nEndSym;"
def pl(x, y, a=0, n="BOLT"): return "Symbol('%s',%s\",%s\",%s);" % (n, x, y, ang(a))
d("symbol-only-defined", SY)
d("symbol", SY + "\n" + pl(0, 0))
d("symbol-twice", SY + "\n" + pl("-1 1/2", 0) + "\n" + pl("1 1/2", 1))
d("symbol-rot30", SY + "\n" + pl(0, 0, 30))
d("symbol-rot90", SY + "\n" + pl(0, 0, 90))
d("symbol-one-rect", "BeginSym('PLAIN');\nRect(-1/2\",1/4\",1/2\",-1/4\");\nEndSym;\n" + pl(0, 0, 0, "PLAIN"))
d("symbol-folder", "NameObject('FIXINGS');\nBeginFolder;\n" + SY + "\nEndFolder;\n" + pl(0, 0))
d("symbol-nested", SY + "\nBeginSym('PAIR');\nBeginGroup;\n%s\n%s\nEndGroup;\nEndSym;\n%s" % (pl(-1, 0), pl(1, 0, 90), pl(0, 0, 0, "PAIR")))
d("symbol-fliphor", proc(SY + "\n" + pl(0, 0) + "\nSelectAll;\nFlipHor;"))
# 3D
X = 'Rect(-1",1/2",1",-1/2");'
END3 = "Rotate3D(%s,%s,%s);\nMove3D(%s);"
def r3(a=0, b=0, c=0, m="0',0',0'"): return END3 % (ang(a), ang(b), ang(c), m)
d("extrude", 'BeginXtrd(0",3");\n%s\nEndXtrd;' % X)
d("extrude-from1to3", 'BeginXtrd(1",3");\n%s\nEndXtrd;' % X)
d("extrude-oval", 'BeginXtrd(0",3");\nOval(-1",1",1",-1");\nEndXtrd;')
d("extrude-poly", 'BeginXtrd(0",3");\nClosePoly;\n%s\nEndXtrd;' % P)
d("extrude-two-shapes", 'BeginXtrd(0",3");\n%s\nFillPat(0);\nOval(-1/4",1/4",1/4",-1/4");\nEndXtrd;' % X)
for n, a in (("x30", (30, 0, 0)), ("y30", (0, 30, 0)), ("z30", (0, 0, 30)), ("x30-y45-z10", (30, 45, 10))):
    d("extrude-rot-" + n, 'BeginXtrd(0",3");\n%s\nEndXtrd;\n%s' % (X, r3(*a)))
d("extrude-moved", 'BeginXtrd(0",3");\n%s\nEndXtrd;\n%s' % (X, r3(m='1/2",1/4",2"')))
d("multi-extrude", 'BeginMXtrd(0",3");\n%s\nRect(-1/2",1/4",1/2",-1/4");\nEndMXtrd;' % X)
def sw(s=0, a=360, g=10, p='0"', o='Rect(0",2",1",0");'): return "BeginSweep(%s,%s,%s,%s);\n%s\nEndSweep;" % (ang(s), ang(a), ang(g), p, o)
d("sweep", sw())
d("sweep-90", sw(a=90)); d("sweep-start45-90", sw(s=45, a=90)); d("sweep-seg30", sw(g=30)); d("sweep-seg90", sw(g=90))
d("sweep-pitch1", sw(a=720, g=30, p='1"')); d("sweep-triangle-seg90", sw(g=90, o='ClosePoly;\nPoly(\n0",0",\n1",0",\n0",2"\n);'))
d("sweep-line-seg90", sw(g=90, o='MoveTo(1",0");\nLineTo(1/2",2");')); d("sweep-oval-seg90", sw(g=90, o='Oval(0",1",1",0");'))
d("sweep-seg90-rot30", sw(g=90) + "\n" + r3(30, 0, 0))
d("mesh-from-extrude", proc('BeginXtrd(0",3");\n%s\nEndXtrd;\nSelectAll;\nDoMenu(MCon2Mesh,NoKey);' % X))
d("mesh-from-sweep-seg90", proc(sw(g=90) + "\nSelectAll;\nDoMenu(MCon2Mesh,NoKey);"))
d("poly3d", 'Poly3D(\n-1",-1",0",\n1",-1",0",\n1",1",1",\n-1",1",2"\n);')
d("poly3d-from-extrude", proc('BeginXtrd(0",3");\n%s\nEndXtrd;\nSelectAll;\nDoMenu(MCon23D,NoKey);' % X))
for n, m in (("front", "MFrntView"), ("left", "MLeftView"), ("right", "MRightView"), ("back", "MBackView"), ("bottom", "MBotView")):
    d("extrude-view-" + n, proc('BeginXtrd(0",3");\n%s\nEndXtrd;\nDoMenu(%s,NoKey);' % (X, m)))
# worksheets
def sh(cells, rows=3, cols=2, pre="", at='-2",1"'):
    s = "SprdSheet(%s,%d,%d);\nSprdFormat(0,0,'','');\nSprdAlign(0);\nSprdWidth(34);\n%s" % (at, rows, cols, pre)
    return s + "\n".join("LoadCell(%d,%d,'%s');" % c for c in cells)
N2 = [(1, 1, "10"), (2, 1, "20")]
d("sheet-empty", sh([])); d("sheet-number", sh([(1, 1, "10")])); d("sheet-numbers", sh([(1, 1, "-1.5"), (2, 1, "0"), (3, 1, "1234567.891"), (1, 2, "0.001"), (2, 2, "1e10")]))
d("sheet-text", sh([(1, 1, "Bolts"), (2, 1, "Nuts")]))
F = {"const": "=5", "const-real": "=2.5", "ref-a1": "=A1", "ref-a2": "=A2", "ref-b1": "=B1", "add": "=A1+A2", "sub": "=A1-A2", "mul": "=A1*A2", "div": "=A1/A2", "pow": "=A1^2",
     "neg": "=-A1", "brackets": "=(A1+A2)*3", "order": "=A1+A2*3", "sin": "=SIN(A1)", "sqrt": "=SQRT(A1)", "round": "=ROUND(A1)", "sum": "=SUM(A1..A2)", "sum-colon": "=SUM(A1:A2)", "bad": "=A1+",
     "count": "=COUNT(Object:''Selected'')", "count-type": "=COUNT(Object:''Rect'')", "area-class": "=AREA(Class:''None'')", "count-named": "=COUNT(Name:''PLATE'')", "greater": "=A1>A2", "and": "=(A1>5)AND(A2>5)", "if": "=IF(A1>A2,1,2)", "string": "=''abc''"}
for n, f in F.items(): d("sheet-f-" + n, sh(N2 + [(3, 1, f)]))
# Export > Text writes the cells of an open worksheet only, so all but this one stay open
d("sheet-f-add-closed", sh(N2 + [(3, 1, "=A1+A2")]) + "\nDoMenu(MCloseSprd,NoKey);")
d("sheet-f-many", sh(N2 + [(3, 1, "=A1+A2"), (1, 2, "=A1*2"), (2, 2, "=B1-A2"), (3, 2, "=A3/B1")]))
def col(l): return [(i + 1, 1, f) for i, f in enumerate(l)]
d("sheet-f-maths", sh([(1, 2, "0.5"), (2, 2, "3")] + col(["=%s(B1)" % f for f in "sin cos tan asin acos atan log ln exp sqrt int round deg2rad rad2deg".split()] + ["=min(B1,B2)", "=max(B1,B2)", "=sum(B1,B2)", "=average(B1,B2)"]), 18, 2, at='-2",2"'))
d("sheet-f-operators", sh([(1, 2, "7"), (2, 2, "3")] + col(["=B1" + o + "B2" for o in ("+", "-", "*", "/", "^", "**", " mod ", " div ", "=", "<>", "<", ">", "<=", ">=")] + ["=true", "=false", "=pi", "=not(B1=B2)", "=(B1=7) or (B2=7)", "=(B1=7) | (B2=7)", "=(B1=7) & (B2=7)", "=(B1=7) and (B2=7)"]), 22, 2, at='-2",2"'))
d("sheet-f-objects", "NameObject('PLATE');\n" + 'Rect(0",-1",2",-2");\n' + sh(col(["=%s(name:''PLATE'')" % f for f in "count area perim length width height angle xcenter ycenter topbound botbound leftbound rightbound depth volume srfcarea".split()]), 16, 1, at='-2",2"'))
d("sheet-f-criteria", "NameClass('PARTS');\n" + 'Rect(0",-1",2",-2");\nNameClass(\'None\');\n' + sh(col(["=count(%s)" % c for c in ("class:''PARTS''", "name:''X''", "kind:''Rect''", "object:''Rect''", "layerName:''Untitled''", "fPattern:1", "lineWeight:1", "lineStyle:2", "foreColor:0", "symName:''BOLT''", "class:''PARTS''.kind:''Rect''")]), 11, 1, at='-2",2"'))
for n, p in (("dec2", "SprdFormat(1,2,'','');"), ("comma", "SprdFormat(2,2,'','');"), ("sci", "SprdFormat(3,2,'','');"), ("frac", "SprdFormat(4,8,'','');"), ("header", "SprdFormat(1,2,'$','ea');")): d("sheet-number-" + n, sh([(1, 1, "1234.5")], pre=p + "\n"))
for a in (1, 2, 3): d("sheet-number-align%d" % a, sh([(1, 1, "10")], pre="SprdAlign(%d);\n" % a))
for k, b in enumerate(("top", "left", "bottom", "right")): d("sheet-number-border-" + b, sh([(1, 1, "10")], pre="SprdBorder(%s);\n" % ",".join("TRUE" if i == k else "FALSE" for i in range(4))))
d("sheet-number-wide", sh([(1, 1, "10")], pre="SprdWidth(20);\n")); d("sheet-number-bold", sh([(1, 1, "10")], pre="TextFace([Bold]);\n"))
d("sheet-number-size18", "TextSize(18);\n" + sh([(1, 1, "10")]))
# the rest of the work is done with the mouse: see post/
d("dim-h", R); d("dim-v", R); d("dim-diagonal", L); d("dim-angular", 'MoveTo(0",0");\nLineTo(2",0");\nMoveTo(0",0");\nLineTo(1 1/2",1 1/2");')
d("dim-h-mm", "Units(2,100);\nRect(-50mm,25mm,50mm,-25mm);"); d("quarter-arc", ""); d("quarter-arc-rot90", "");
d("pict-as-objects", ""); d("pict-as-picture", ""); d("view-saved", R); d("symbol-to-group", SY + "\n" + pl(0, 0) + "\nDoMenu(MSym2Group,NoKey);"); d("rect-to-lines", R + "\nDoMenu(MCnvrtLine,NoKey);"); d("oval-to-polygon", 'Oval(-1",1",1",-1");\nDoMenu(MCnvrtPoly,NoKey);')
d("rects-added", 'Rect(-2",1",1",-1");\nRect(-1",1/2",2",-1 1/2");\nDoMenu(MAddSurf,NoKey);')
# mixed
d("mixed", "\n".join(["BeginSym('HOLE');\nOval(-1/8\",1/8\",1/8\",-1/8\");\nEndSym;", lay("PLAN", "FillPat(13);\nFillFore(0,0,65535);\n%s\nFillPat(1);\nRRect(-1\",1/2\",1\",-1/2\",1/4\",1/4\");" % R), pl("-1 1/2", "1/2", 0, "HOLE"), pl("1 1/2", "-1/2", 0, "HOLE"),
   'Arc(-1/2",1/2",1/2",-1/2",%s,%s);' % (ang(0), ang(180)), "BeginGroup;\n%s\n%s\nEndGroup;" % ('MoveTo(-2",0");\nLineTo(2",0");', 'MoveTo(0",-1");\nLineTo(0",1");'),
   lay("NOTES", "NameClass('NOTES');\n" + txt("Cover plate", "TextSize(14);\n", '-1",-1 1/4"')), 'BeginXtrd(0",1");\nRect(2 1/2",1",3",0");\nEndXtrd;', "SprdSheet(-3\",-1 3/4\",2,2);\nLoadCell(1,1,'2');\nLoadCell(2,1,'=A1*2');"]))
d("many-400", "\n".join(('Rect(%.2f",%.2f",%.2f",%.2f");' if (i + j) % 2 == 0 else 'Oval(%.2f",%.2f",%.2f",%.2f");') % (i/4-2.5, j/4-2.3, i/4-2.35, j/4-2.45) for i in range(20) for j in range(20)))

if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for n, s in D.items():
        assert len(n) <= 28, n
        open(os.path.join(o, n + ".txt"), "wb").write((PRE + s + "\n").replace("\n", "\r").encode("mac_roman"))
    open(os.path.join(o, "..", "names"), "w").write("\n".join(D) + "\n"); print(len(D))
