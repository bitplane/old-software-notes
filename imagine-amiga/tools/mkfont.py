# our own tiny PostScript Type 1 font: L (straight lines) and O (Bezier curves, with a hole)
import sys
def enc(data, r):
    out = bytearray()
    for p in data:
        c = p ^ (r >> 8); r = ((c + r) * 52845 + 22719) & 0xffff; out.append(c)
    return bytes(out)
def num(v):
    if -107 <= v <= 107: return bytes([v + 139])
    s, v2 = (247, v - 108) if v > 0 else (251, -v - 108)
    return bytes([s + v2 // 256, v2 % 256])
OPS = dict(hsbw=13, rmoveto=21, rlineto=5, rrcurveto=8, closepath=9, endchar=14)
def cs(text): return enc(b"\0\0\0\0" + b"".join(bytes([OPS[t]]) if t in OPS else num(int(t)) for t in text.split()), 4330)
glyphs = {
 ".notdef": "0 250 hsbw endchar",
 "L": "0 600 hsbw 100 0 rmoveto 400 0 rlineto 0 100 rlineto -300 0 rlineto 0 600 rlineto -100 0 rlineto closepath endchar",
 "O": "0 800 hsbw 400 0 rmoveto 166 0 300 157 0 350 rrcurveto 0 193 -134 350 -300 0 rrcurveto -166 0 -300 -157 0 -350 rrcurveto 0 -193 134 -350 300 0 rrcurveto closepath "
      "0 150 rmoveto -110 0 -150 90 0 200 rrcurveto 0 110 40 200 150 0 rrcurveto 110 0 150 -90 0 -200 rrcurveto 0 -110 -40 -200 -150 0 rrcurveto closepath endchar",
}
p = bytearray(b"dup /Private 8 dict dup begin\n/RD {string currentfile exch readstring pop} executeonly def\n/ND {def} executeonly def\n/NP {put} executeonly def\n/BlueValues [] def\n/MinFeature {16 16} def\n/password 5839 def\n/lenIV 4 def\n")
p += b"2 index /CharStrings %d dict dup begin\n" % len(glyphs)
for n, t in glyphs.items():
    b = cs(t); p += b"/%s %d RD " % (n.encode(), len(b)) + b + b" ND\n"
p += b"end\nend\nreadonly put\nnoaccess put\ndup /FontName get exch definefont pop\nmark currentfile closefile\n"
h = enc(b"\0\0\0\0" + bytes(p), 55665).hex()
head = """%!PS-AdobeFont-1.0: OldcadTest 1.0
12 dict begin
/FontInfo 2 dict dup begin
/FullName (OldcadTest) readonly def
/FamilyName (OldcadTest) readonly def
end readonly def
/FontName /OldcadTest def
/PaintType 0 def
/FontType 1 def
/FontMatrix [0.001 0 0 0.001 0 0] readonly def
/Encoding StandardEncoding def
/FontBBox {0 0 800 700} readonly def
currentdict end
currentfile eexec
"""
body = "".join(h[i:i+64] + "\n" for i in range(0, len(h), 64))
open(sys.argv[1], "w", newline="\n").write(head + body + ("0" * 64 + "\n") * 8 + "cleartomark\n")
