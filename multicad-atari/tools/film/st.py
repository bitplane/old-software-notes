"""Drive Hatari by its own clock: everything is timed in emulated frames (71.4 a second), so a busy host only makes the
take slower, never uneven. Position and clock are read through Hatari's debugger, motion goes in as relative X events."""
import os, re, subprocess, time
from pathlib import Path
W = Path(os.environ.get("WORK", Path.home() / "tmp/oc-film-multicad-atari"))
HZ = 71.4
class ST:
    pace = 1.0
    def __init__(s, display=":358"):
        s.env = dict(os.environ, DISPLAY=display)
        s.x = subprocess.Popen(["xdotool", "-"], stdin=subprocess.PIPE, text=True, env=s.env)
        s.log = open(W / "hatari.log", "rb"); s.log.seek(0, 2); s.buf = b""
        s.q(); s.pos()
    def xdo(s, *a):
        s.x.stdin.write(" ".join(map(str, a)) + "\n"); s.x.stdin.flush()
    def ctl(s, c):
        fd = os.open(W / "hatari.fifo", os.O_WRONLY | os.O_NONBLOCK)
        os.write(fd, (c + "\n").encode()); os.close(fd)
    def ask(s, cmd, rx):
        # one command at a time: Hatari drops the second of two that arrive together
        s.log.seek(0, 2); s.buf = b""; s.ctl("hatari-debug " + cmd)
        end = time.monotonic() + 90; again = time.monotonic() + 6
        while time.monotonic() < end:
            s.buf += s.log.read(); m = re.search(rx, s.buf, re.I)
            if m: return m
            if time.monotonic() > again: again += 6; s.ctl("hatari-debug " + cmd)
            time.sleep(0.003)
        raise RuntimeError("no answer from Hatari")
    def q(s):
        """the emulated frame counter (_vbclock at $462)"""
        s.v = int(s.ask("m b $462-$466", rb"00000462: ((?:[0-9A-F]{2} ){4})")[1].replace(b" ", b""), 16); return s.v
    def pos(s):
        b = bytes.fromhex(s.ask("m b $21EC-$21F0", rb"000021EC: ((?:[0-9A-F]{2} ){4})")[1].decode())
        s.p = (b[0] << 8 | b[1], b[2] << 8 | b[3]); return s.p
    def now(s): return s.q() / HZ
    def until(s, t):
        while s.now() < t: time.sleep(0.01)
    def wait(s, sec): s.until(s.v / HZ + sec)
    def rel(s, dx, dy):
        s.xdo("mousemove", 320, 200, "mousemove_relative", "--", dx, dy)
    def move(s, x, y, sec=None):
        s.q(); x0, y0 = s.pos(); t0 = s.v
        d = ((x - x0) ** 2 + (y - y0) ** 2) ** .5
        if sec is None: sec = min(1.3, 0.35 + d / 480) * s.pace
        n = max(1, sec * HZ); sent = (x0, y0); still = 0
        for _ in range(4000):
            u = min(1, (s.v - t0) / n); e = u * u * (3 - 2 * u)
            want = (round(x0 + (x - x0) * e), round(y0 + (y - y0) * e))
            if u >= 1:
                # let earlier motion land, then correct what is left
                s.waitv(3)
                if s.pos() == (x, y): return
                s.rel(max(-60, min(60, x - s.p[0])), max(-60, min(60, y - s.p[1]))); s.waitv(4); continue
            if want != sent:
                s.rel(want[0] - sent[0], want[1] - sent[1]); sent = want
            v = s.v
            while s.q() <= v: pass
        raise RuntimeError(f"pointer stuck at {s.p}, wanted {(x, y)}")
    def waitv(s, n):
        v = s.v
        while s.q() < v + n: pass
    def click(s, b=1, hold=8):
        s.waitv(12); s.xdo("mousedown", b); s.waitv(hold); s.xdo("mouseup", b); s.waitv(8)
    def c(s, x, y, b=1, sec=None): s.move(x, y, sec); s.click(b)
    def drag(s, a, b, sec=None):
        s.move(*a); s.waitv(5); s.xdo("mousedown", 1); s.waitv(8); s.move(*b, sec); s.waitv(6); s.xdo("mouseup", 1); s.waitv(8)
    def key(s, k, hold=5):
        s.xdo("keydown", k); s.waitv(hold); s.xdo("keyup", k); s.waitv(6)
    def type(s, text, gap=6):
        for ch in text:
            if ch.isupper():
                s.xdo("keydown", "Shift_L"); s.waitv(5); s.key(ch.lower(), 4); s.xdo("keyup", "Shift_L"); s.waitv(4); s.waitv(2); continue
            s.key({" ": "space", ".": "period", "-": "minus", "/": "slash", ",": "comma"}.get(ch, ch)); s.waitv(gap)
    def shot(s, name):
        s.waitv(4); subprocess.run(["import", "-window", "root", str(W / "shots" / f"{name}.png")], env=s.env, check=True)
    def menu(s, tx, ey, look=0.6):
        """from below up to the title, let the menu paint, glide down to the entry, click"""
        s.move(tx, 60); s.move(tx, 8, 0.3); s.wait(look); s.move(tx, ey, 0.45); s.wait(0.2); s.click(); s.wait(0.3)
def P(x, y): return round(20 + 20 * x), round(36 + 20 * y)      # sheet cm -> screen at the starting size
TOOL = {"line": 246, "rect": 340, "circle": 364, "quarter": 389, "text": 436, "select": 461, "copy": 485, "bin": 510}
LAYER = {1: 13, 2: 38, "S1": 157}
class Arcade(ST):
    def tool(s, n): s.c(TOOL[n], 389)
    def layer(s, n): s.c(LAYER[n], 389)
    def at(s, x, y, b=1, sec=None): s.c(*P(x, y), b, sec)
    def rect(s, a, b, sec=0.9): s.at(*a); s.wait(0.12); s.at(*b, 1, sec); s.wait(0.15)
    def line(s, *pts):
        for p in pts: s.at(*p); s.wait(0.1)
        s.xdo("mousedown", 3); s.waitv(8); s.xdo("mouseup", 3); s.waitv(10)
    def carry(s, a, b, sec=1.0):
        """right button on the selection at a, let go, move by b-a, left click"""
        s.move(*P(*a)); s.click(3, 14); s.wait(0.2); s.move(*P(*b), sec); s.wait(0.35); s.click(1, 16); s.wait(0.35)
