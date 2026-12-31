"""Driver with which testdata/fine was made. Needs st.py (film/tools/st.py) beside it, a running Hatari (start.sh)
and WORK set to the work folder. a = A(":N"); a.new(); a.rect(); a.save("NAME"); a.reopen("NAME")."""
import os, sys, time, shutil, subprocess
from pathlib import Path
W = Path(os.environ["WORK"]); T = W / "st/ARCADE/T"
sys.path.insert(0, str(Path(__file__).parent))
from st import ST

def P(x, y): return round(19 + 20 * x), round(35 + 20 * y)   # sheet cm -> screen at the starting size
TOOLX = {n: 245 + 24 * (n - 1) for n in range(1, 18)}
LX = [13, 37, 61, 85, 109, 133]                              # buttons B1..B6
SX = [165, 189, 212]                                         # buttons S1..S3

class A(ST):
    def hatari(s, c): s.ctl(c); time.sleep(0.8)
    def snap(s): s.hatari(f"hatari-debug statesave {W}/clean.sav"); time.sleep(1.5)
    def back(s):
        s.hatari(f"hatari-debug stateload {W}/clean.sav"); time.sleep(1.0); s.q(); s.wait(0.5)
    def tool(s, n): s.c(TOOLX[n], 388)
    def lay(s, n): s.c(LX[n - 1], 388)
    def new(s): s.back(); s.lay(1); s.wait(0.2); s.lay(1); s.wait(0.3)
    def at(s, x, y, b=1): s.move(*P(x, y)); s.wait(1.0); s.click(b)
    def rclick(s): s.c(399, 299, 3)
    def draw(s, tool, *pts, end=False):
        s.tool(tool)
        for p in pts: s.at(*p); s.wait(0.15)
        if end: s.rclick()
    def rect(s, a=(2, 4), b=(8, 8)): s.draw(5, a, b)
    def tri(s): s.draw(3, (2, 4), (8, 4), (8, 8), (2, 4), (2, 4))
    def circle(s, c=(10, 8), r=3): s.draw(6, c, (c[0] + r, c[1]), (c[0] + r, c[1]), (c[0] + r, c[1]))
    def select(s, a=(0.3, 0.3), b=(29, 16.5)):
        s.tool(10); s.drag(P(*a), P(*b)); s.wait(0.6)
    def k(s, key): s.move(320, 200); s.key(key); s.wait(0.8)
    def name(s, n, w=1.5):
        s.wait(w); s.key("Escape"); s.wait(w); s.type(n); s.key("Return"); s.wait(1.5)
    def esc_save_mode(s): s.c(500, 330); s.wait(0.4)
    def pic(s, n): s.move(620, 370); s.wait(0.5); s.shot(n)
    def save(s, n, layer=1, ext="BID", leave=True):
        if leave: s.tool(10); s.c(400, 300); s.wait(0.3)
        s.move(320, 200); s.key("j"); s.wait(0.5); s.lay(layer); s.name(f"{n}.{ext}"); s.esc_save_mode()
        f = T / f"{n}.{ext}"
        print("ok" if f.exists() else "MISSING", n, f.stat().st_size if f.exists() else "", flush=True)
        s.pic("d_" + n)
    def savez(s, n):
        s.move(320, 200); s.key("s"); s.name(f"{n}.ZNG"); s.esc_save_mode()
        f = T / f"{n}.ZNG"
        print("ok" if f.exists() else "MISSING", n, f.stat().st_size if f.exists() else "", flush=True)
        s.pic("d_" + n)
    # --- attribute windows ---
    def attr(s, pat=None, style=None, width=None, mode=None, outline=False, fill=False):
        s.k("o")
        if pat is not None: s.c(100 + 40 * (pat // 9), 81 + 32 * (pat % 9))
        if style: s.c(300, 73 + 32 * (style - 1))
        if width: s.c(388, 73 + 32 * ((width - 1) // 2))
        if mode: s.c(552, 73 + 32 * (mode - 1))
        if outline: s.c(552, 217)
        if fill: s.c(552, 265)
        s.c(540, 329); s.wait(0.6)
    def tattr(s, **kw):     # height=[arrow,...] slant angle thick ; arrows: <<< << < > >> >>>
        s.k("t")
        X = {"<<<": 347, "<<": 387, "<": 427, ">": 467, ">>": 507, ">>>": 547}
        Y = {"height": 89, "slant": 121, "angle": 153, "thick": 185}
        for what, arrows in kw.items():
            s.c(419, Y[what])
            for a in arrows: s.c(X[a], 233)
        s.shot("ta"); s.c(532, 329); s.wait(0.6)
    def text(s, string, at=(4, 5), keys=None):
        s.tool(9); s.move(*P(*at)); s.wait(0.5)
        if keys is None: s.type(string, 10)
        else: keys(s)
        s.key("Return"); s.wait(3.0); s.click(1, 16); s.wait(1.5)
    # --- reopen ---
    def reopen(s, n, ext="BID"):
        s.back()
        mark = (W / "hatari.log").stat().st_size
        s.move(320, 200)
        if ext == "BID":
            s.key("g"); s.wait(0.5); s.lay(1); s.name(f"{n}.BID", 0.8); s.wait(0.5); s.c(320, 200); s.wait(0.3); s.lay(1); s.wait(1.0)
        else:
            s.key("y"); s.wait(1.0); s.name(f"{n}.ZNG", 0.8); s.wait(4.0); s.c(320, 200); s.wait(1.0)
        s.pic("o_" + n)
        with open(W / "hatari.log", "rb") as f:
            f.seek(mark); got = f.read()
        ok = f'Fopen("C:\\ARCADE\\T\\{n}.{ext}"'.encode() in got
        print("opened" if ok else "NOTOPENED", n, flush=True)

def loadsym(s):
    s.new(); s.move(320, 200); s.key("g"); s.wait(.8); s.c(SX[0], 388); s.wait(1.5); s.key("Return"); s.wait(4); s.c(320, 200); s.wait(1)
def place(s, xy, to=None):
    s.c(SX[0], 388); s.wait(2.5); s.c(*xy); s.wait(2.5)

def carry(s, a, b):
    """pick the selection up with the right button at cm point a, put it down (right button) at b"""
    s.move(*P(*a)); s.click(3, 14); s.wait(1); s.move(*P(*b)); s.wait(1); s.click(3, 20); s.wait(2)

def loadmine(s):
    s.new(); s.move(320, 200); s.key("g"); s.wait(.8); s.c(SX[0], 388); s.wait(1.5); s.name("MINE.SMD"); s.wait(3); s.c(320, 200); s.wait(1)
