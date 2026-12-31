"""mkreadme.py FINE : write README.md of the set: contents from tgcread.py (checked against TigerCad's DXF), notes from the table below."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tgcread, check
N = """
@Empty and lines
empty|a new drawing, saved with nothing in it
line-base|the base for the line drawings
line-reversed|line-base: drawn from the other end
line-horizontal|line-base: ends (100,0)
line-vertical|line-base: ends (0,100)
line-negative|negative coordinates
line-fraction|typed 0.125 -0.333333 to 12.345678 98.7654321
line-tiny|line-base: 100,000 times smaller
line-huge|line-base: 10,000 times larger
line-polar-30deg|typed as `p100 30`: 100 long at 30 degrees
two-lines|line-base: a second line 20 above
two-lines-swapped|two-lines: drawn in the other order
line-arrow-start|line-base: arrow at the start
line-arrow-end-only|line-base: arrow at the end
line-arrows-both|line-base: arrows at both ends
line-bullet-end|line-base: bullet at the end
line-bullets-both|line-base: bullets at both ends
line-bullet-to-arrow|line-base: bullet at the start, arrow at the end
line-thick-dashed|line-base: thick and dashed
line-thin-chain|line-base: thin and chain
line-thick-chain-arrow|line-base: thick, chain, arrow at the end
line-arrow-length-10|line-arrow-end-only: arrow length set to 10 first
line-arrow-length-20|line-arrow-length-10: arrow length 20
line-bullet-diameter-5|bullet at the start, bullet diameter set to 5 first
line-bullet-diameter-10|line-bullet-diameter-5: bullet diameter 10
parameters-only|line-base: arrow length 7 and bullet diameter 9 set, but no arrow or bullet drawn
line-construction-dashed|line-base: drawn in construction mode, dashed
@Circles and arcs
circle-d80|the base for the circles
circle-moved|circle-d80: centre (150,-75)
circle-tiny|circle-d80: diameter 0.001
circle-huge|circle-d80: diameter 1,000,000
circle-200|circle-d80: diameter 200
circle-dashed|circle-d80: dashed
circle-thick|circle-d80: thick
circle-arrow-end|circle-d80: drawn with an arrow at the end
circle-construction|circle-d80: drawn in construction mode
circles-concentric|diameters 40, 80 and 120
circles-parallel-20-twice|circle of diameter 100 and Parallel: offset 20, multiple 2
arc-0-90|the base for the arcs: centre (0,0), points (100,0) and (0,100)
arc-90-0|arc-0-90: the points in the other order, so three quarters
arc-315-45|points (100,-100) and (100,100): crosses 0 degrees
arc-180-270|arc-0-90: opposite quarter
arc-end-far|arc-0-90: second point at (0,250). It only gives the angle
arc-full-turn|arc-0-90: the same point twice
arc-3point-anticlockwise|Arc thru 3 points: (0,0), (50,-50), (100,0)
arc-3point-clockwise|Arc thru 3 points: (0,0), (50,50), (100,0). Stored anticlockwise too
arc-3point-major|Arc thru 3 points: (0,0), (50,120), (100,0)
semicircle-down|from (0,0) to (100,0)
semicircle-up|semicircle-down: from (100,0) to (0,0)
semicircle-sloped|from (0,0) to (60,80)
arc-arrow-end|arc-0-90: arrow at the end
arc-arrow-start|arc-0-90: arrow at the start
arc-bullets-both|arc-0-90: bullets at both ends
arc-dashed|arc-0-90: dashed
arc-chain-thick|arc-0-90: chain, thick
arc-construction|arc-0-90: drawn in construction mode
@Shapes made of lines
rectangle-100x50|corners (0,0) and (100,50)
rectangle-negative|rectangle-100x50: second corner (-100,-50)
rectangle-moved|rectangle-100x50: moved by (30,20)
polygon-3|centre (0,0), centre to corner 100
polygon-5|polygon-3: 5 sides
polygon-12|polygon-3: 12 sides
ellipse-200x100|the two lines of its box, and 72 short lines
ellipse-200x200|ellipse-200x100: box 200 high
curve-4-points|zigzag (0,0) (100,150) (200,0) (300,150) and its fitted curve
curve-5-points|curve-4-points: one more point, (400,0)
line-tangent-from-origin|circle of diameter 100 at (200,0) and the line from (0,0) that touches it
@Text
text-base|the base for the texts: `Shelf` at (0,0), height 25
text-other-word|text-base: `Plate`
text-moved|text-base: at (50,30)
text-height-2.5|text-base: height 2.5, by scaling the text by 0.1 before placing it: the Text Height box took no decimal point
text-height-10|text-base: height 10
text-height-100|text-base: height 100
text-45deg|text-base: turned 45 degrees
text-90deg|text-base: turned 90 degrees
text-180deg|text-base: turned 180 degrees
text-minus-30deg|text-base: turned -30 degrees; stored as 330
text-scaled-2|text-base: made twice as large with Clipboard Transform > Scale
text-one-letter|text-base: `A`. It is in the file, but TigerCad under Wine showed only its corner mark when zoomed to fit, perhaps because the letter would be so large
text-empty|text-base: nothing typed. TigerCad saves it with length 0 and shows its corner mark
text-spaces|two spaces before, between and after the words
text-digits|the digits
text-symbols|all ASCII signs that aren't letters or digits
text-accents|accented letters, one byte each (Windows code page 1252)
text-euro|signs in the 0x80 to 0x9F range of code page 1252
text-long|5 times a sentence was typed; the box took the first 80 characters
text-two|`Shelf` first, then `Plate` 60 above. The later one is first in the file
text-in-construction-mode|text-base: placed in construction mode, which changes nothing: the same bytes
text-changed-height-50|text-base: height changed to 50 afterwards
text-changed-word|text-base: wording changed to `Bracket` afterwards
@Dimensions
dim-horizontal|the base for the linear dimensions: a line 200 long
dim-horizontal-swapped|dim-horizontal: measured from right to left
dim-label-below|dim-horizontal: label at (100,-60)
dim-label-outside|dim-horizontal: label at (280,60)
dim-vertical|a line straight up
dim-sloped|along a line at 36.87 degrees
dim-sloped-measured-flat|dim-sloped: the direction taken from a level line, so it reads 200
dim-fraction|123.4567 long
dim-short|dim-horizontal: measures only the first 20
dim-extra-text|dim-horizontal: additional text `TYP`
dim-extra-long|dim-horizontal: a longer additional text
dim-arrow-length-10|dim-horizontal: arrow length 10 (the figures grow too)
dim-arrow-length-20|dim-arrow-length-10: arrow length 20
dim-two|dim-horizontal: a second one, upright. The later one is first in the file
dim-angle-45|between lines at 0 and 45 degrees
dim-angle-45-swapped|dim-angle-45: the lines picked in the other order; the same measurement
dim-angle-45-other-side|dim-angle-45: label on the opposite side
dim-angle-90|between lines at 0 and 90 degrees
dim-angle-120|between lines at 0 and 120 degrees
dim-angle-extra-text|dim-angle-90: additional text `REF`
dim-radius|the base for these: a circle of diameter 200
dim-radius-inside|dim-radius: label inside the circle
dim-radius-moved|dim-radius: circle and label moved 100 to the right
dim-radius-extra-text|dim-radius: additional text `MAX`
dim-arc-radius|radius of a quarter arc
dim-diameter|dim-radius: Diameter chosen in the box
dim-diameter-extra-text|dim-diameter: additional text `4 OFF`
dim-large-fraction|dim-fraction: arrow length 10, so that the figures can be read
dim-large-sloped|dim-sloped: arrow length 10
dim-large-vertical|dim-vertical: arrow length 10
dim-large-extra-text|dim-extra-text: arrow length 10
dim-large-angle|between lines to (200,0) and (120,160), 53.13 degrees; arrow length 10
dim-large-radius|dim-radius: arrow length 10
dim-large-diameter|dim-diameter: arrow length 10
@Regions and hatching
frame|the outline for these: a rectangle 300 x 200, no region
region-none|frame: a region owned by the bottom line, no hatching
hatch-on-line-left|region-none: hatched left
hatch-on-line-right|region-none: hatched right
hatch-back-to-none|hatch-on-line-left: then set to None
region-on-top-line|hatch-on-line-left: the top line owns it
hatch-owner-deleted|hatch-on-line-left: the owning line deleted; the region goes with it
region-circle|circle-200: a region. The program splits the circle into two half arcs
hatch-circle-left|region-circle: hatched left
hatch-circle-right|region-circle: hatched right
hatch-dome|a line and a half circle, owned by the line
hatch-dome-on-arc|hatch-dome: owned by the arc
hatch-hexagon|six sides
hatch-six-corners|an L-shaped outline
hatch-two-shapes|two rectangles, one hatched each way
hatch-copied-scaled-2|a hatched rectangle, and a copy twice as large; the hatching comes along
crossed-before|frame: a line through it, one inside, one outside, and a circle of diameter 40 inside
region-delete-inside|crossed-before: Region > Delete, Inside
region-delete-outside|crossed-before: Region > Delete, Outside. The owning line goes too
region-delete-overlapping|region-delete-inside: with Include Overlappers
region-delete-split|region-delete-overlapping: with Split at Boundary
region-trim-inside|crossed-before: Region > Trim, Inside: keeps the inner part of the long line
region-trim-outside|crossed-before: Region > Trim, Outside
region-move-stretch|crossed-before: Region > Move by (0,-300) with Stretch Overlappers
region-to-construction|crossed-before: what is inside turned into construction lines
@Changed after drawing
line-moved-by-0-100|line-base: moved up 100
line-changed-to-thick-dashed|line-base: style changed afterwards; the same as line-thick-dashed
line-changed-dash-only|drawn thick with an arrow at the end, then only the dash changed
line-changed-to-construction|line-base: converted
construction-changed-to-normal|line-base: drawn in construction mode, then converted; the same bytes as line-base
construction-erased|a construction line and a normal line, then Erase Construction
lines-before-delete|two lines, 60 apart
line-deleted|lines-before-delete: the lower one deleted. Nothing of it stays in the file
line-deleted-other|lines-before-delete: the upper one deleted
line-delete-undone|line-deleted: then Undo. The line comes back at the end of the file
line-delete-undone-redone|line-delete-undone: then Redo
copy-settings|a thick dashed line, then Copy Settings from it and a second line
corner-before|two crossing lines
corner-joined|corner-before: Join, picked on the left and above
fillet-radius-10|corner-before: Fillet, radius 10
fillet-radius-50|fillet-radius-10: radius 50
crossing-before|two lines that cross in the middle
crossing-joined-left-up|crossing-before: Join, picked on the left and above
crossing-joined-right-down|crossing-before: Join, picked on the right and below
extend-horizontal|lines (0,0)-(100,0) and (200,-50)-(200,150): the first extended to the second
extend-vertical|extend-horizontal: the second picked last, so it is the one that was cut
@Copies
ell-shape|two lines, the shape that is copied below
copy-pasted|ell-shape: a copy at (150,100)
copy-pasted-twice|copy-pasted: another at (-150,-100)
cut-pasted|copy-pasted: cut instead of copied
copy-rotated-30|copy-pasted: the copy turned 30 degrees
copy-rotated-90|copy-pasted: the copy turned 90 degrees
copy-scaled-2|copy-pasted: the copy twice as large
copy-scaled-half|copy-pasted: the copy half as large
copy-mirrored-horizontal|copy-pasted: Mirror > Horizontal, upside down
copy-mirrored-vertical|copy-pasted: Mirror > Vertical, left to right
row-of-5|a circle, and Paste Multiple > Row, 5 copies 120 apart. The first lies on the original
round-6-turned|Paste Multiple > Arc: 6 copies, 60 degrees each, turned
round-6-upright|round-6-turned: without Auto rotate
round-4-over-90|round-6-turned: 4 copies over 90 degrees in all
@Larger
everything|hatched outline, circle, thin chain line, dimension, text and a construction line
many-400-lines|two rows of 100 pasted copies of ell-shape
"""
def p(q): return "(" + ", ".join("%.10g" % v for v in q) + ")"
CO = {"0x00000000": "", "0x02e6e0b0": ", construction", "0x00969696": ""}
def say(e):
    s = ""
    if e["type"] == "line": s = f"line {p(e['line'][:2])}-{p(e['line'][2:])}"
    elif e["type"] == "arc":
        s = f"circle, centre {p(e['centre'])}, radius {e['radius']:.10g}" if e["sweep_deg"] == 360 else \
            f"arc, centre {p(e['centre'])}, radius {e['radius']:.10g}, from {e['from_deg']:.6g}° through {e['sweep_deg']:.6g}°"
    elif e["type"] == "text": s = f"text `` {e['text']} `` at {p(e['at'])}, height {e['height']:.6g}" + (f", {e['angle_deg']:.6g}°" if e["angle_deg"] else "")
    else:
        s = f"{e['kind']} dimension, value {e['value']:.10g}, label {p(e['label_at'])}" + (f", text `{e['added_text']}`" if e["added_text"] else "")
    if e["type"] in ("line", "arc"):
        s += {0: ", thin", 1: "", 2: ", thick"}[e["width"]] + ["", ", dashed", ", chain"][e["dash"]]
        s += ["", ", bullet at the start", ", arrow at the start"][e["start"]] + ["", ", bullet at the end", ", arrow at the end"][e["end"]] + CO[e["colour"]]
    if "region" in e: s += f", owns a region of {len(e['region']['boundary'])} pieces, hatch {e['region']['hatch']}"
    return s.replace("|", "\\|")
fine = sys.argv[1]
have = {f[:-4] for f in os.listdir(fine) if f.endswith(".tgc")}; listed = set(); out = []
for l in N.strip().splitlines():
    if l[0] == "@":
        out += ["", "## " + l[1:], "", "| File | What it is | Exact contents | Pair of |", "|---|---|---|---|"]; continue
    n, d = l.split("|", 1); listed.add(n); pair = ""
    if ": " in d and d.split(": ")[0].replace(".", "").replace("-", "").isalnum() and d.split(": ")[0] in N.replace("|", "\n").split("\n"): pair, d = d.split(": ", 1)
    if n not in have: print("MISSING", n); continue
    r = tgcread.read(f"{fine}/{n}.tgc"); es = r["elements"]
    c = "; ".join(map(say, es[:12])) + (f"; … {len(es)} elements in all" if len(es) > 12 else "") or "nothing"
    a = [f"{w} {v:g}" for w, v in (("arrow length", r["arrow_length"]), ("bullet diameter", r["bullet_diameter"])) if v != -1]
    if a: c += f". *{', '.join(a)}*"
    if not os.path.exists(f"{fine}/pictures/{n}.png"): print("NO PICTURE", n)
    out.append(f"| [{n}](pictures/{n}.png) | {d} | {c} | {pair} |")
print("NOT LISTED", sorted(have - listed))
head = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "readme-head.md")).read().replace("COUNT", str(len(have)))
open(fine + "/README.md", "w").write(head + "\n".join(out) + "\n")
