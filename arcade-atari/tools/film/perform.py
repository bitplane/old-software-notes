#!/usr/bin/env python3
"""perform.py [--rec] [FIRST [LAST]]: does the drawing cue by cue, timed to the voice in Hatari's own frames.
cues.tsv: cue, first frame, last frame (frames of the machine since power-on); rec.txt: the frame the AVI starts at."""
import sys, wave, subprocess
from st import *
BRICK, FILL, OK, THICK = (139, 81), (552, 265), (540, 329), (388, 105)
def Z(x, y): return round(20 + 50 * x), round(36 + 50 * y)      # sheet cm -> screen, one step closer
s = Arcade()
def at(x, y, b=1, sec=None): s.c(*Z(x, y), b, sec)
def go(x, y, sec=None): s.move(*Z(x, y), sec)
def jiggle(): s.wait(.1); s.rel(3, 2); s.waitv(6); s.rel(-3, -2); s.waitv(10)
def rect(a, b, sec=0.8): at(*a); s.wait(.1); at(*b, 1, sec); s.wait(.15)
def line(*p):
    for q in p: go(*q); jiggle(); s.click(); s.wait(.08)
    s.click(3); s.wait(.15)
def carry(a, b, sec=1.0): go(*a); s.wait(.1); s.click(3); s.wait(.2); go(*b, sec * s.pace); s.wait(.25); s.click(3); s.wait(.35)
def attr(): s.c(557, 389); s.wait(.7)
def ok(): s.c(*OK); s.wait(.5)
def symbol(x, y): s.c(157, 389); s.wait(.6); s.c(x, y); s.wait(.4)
def pace(p): s.pace = p
def empty(): at(8.6, 4.6); s.wait(.2)
def text(t, x, y): s.tool("text"); go(x, y); s.type(t, 4); s.wait(.25); s.key("Return"); s.wait(.2); s.click(); s.wait(.3)
def title(): s.tool("text"); go(.7, 6.2); s.type("SHOP WIRING", 14); s.wait(.3); s.key("Return"); s.wait(.3); s.click(); s.wait(.5)
def name(t): s.wait(.9); s.key("Escape"); s.wait(.6); s.type(t, 10); s.wait(.5); s.key("Return"); s.wait(1.2)
def savelayer(n, t): go(6, 5.9); s.key("j"); s.wait(.3); s.layer(n); name(t); empty(); s.click(3); s.wait(.3)
BOX = (3.2, 2.75); BOX2 = (9.0, 2.75); LAMP = (6.1, 2.75)
exec(open(W / "scripts/cues.py").read())
def main():
    a = [x for x in sys.argv[1:] if x != "--rec"]; rec = "--rec" in sys.argv
    names = [l.split(" | ")[0] for l in open(W / "script.txt") if " | " in l]
    names = [n for n in names if n in CUES]
    names = [n for n in names if n[:2] != "01"] + [n for n in names if n[:2] == "01"]   # the opening is filmed last
    if a: names = names[names.index(a[0]):(names.index(a[1]) + 1 if len(a) > 1 else None)]
    if rec:
        v0 = s.q(); s.ctl("hatari-shortcut recanim"); s.waitv(10); open(W / "rec.txt", "w").write(str(v0))
    with open(W / "cues.tsv", "a") as out:
        for n in names:
            with wave.open(str(W / "voice" / f"{n}.wav")) as f: sec = f.getnframes() / f.getframerate()
            t0 = s.now(); v0 = s.v; late = []
            for frac, act, *args in CUES[n]:
                due = t0 + .3 + frac * sec; late.append(round(s.now() - due, 1)); s.until(due); act(*args)
            s.q(); done = s.v / HZ - t0; s.until(t0 + .3 + sec + TAIL.get(n, .5)); s.q()
            print(n, f"voice {sec:.1f} actions {done:.1f} cue {(s.v - v0) / HZ:.1f} late", late, flush=True)
            print(n, v0, s.v, sep="\t", file=out, flush=True)
            subprocess.run(["import", "-window", "root", str(W / "shots" / f"p{n}.png")], env=s.env)
    if rec: s.wait(.5); s.ctl("hatari-shortcut recanim"); s.waitv(20)
main()
