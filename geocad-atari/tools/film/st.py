"""Drive Hatari by its own clock: moves and clicks are timed in emulated frames, so a busy host only makes the take slower,
never uneven. Positions are pixels of the 640x400 picture (the ST's own y is half of it)."""
import os, re, subprocess, time
from pathlib import Path
W = Path(os.environ["WORK"])
HZ = 71.47
MENUS = {'datei': (108, 10), 'arbeiten': (176, 10), 'parameter': (260, 10)}
KEYS = {" ": "space", ".": "period", "-": "minus", "/": "slash", ",": "comma", "*": "asterisk"}
class ST:
    pace = 1.0
    def __init__(s, display=":363"):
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
        s.log.seek(0, 2); s.buf = b""; s.ctl("hatari-debug " + cmd)
        end = time.monotonic() + 40; again = time.monotonic() + 6
        while time.monotonic() < end:
            s.buf += s.log.read(); m = re.search(rx, s.buf, re.I)
            if m: return m
            if time.monotonic() > again: again += 6; s.ctl("hatari-debug " + cmd)
            time.sleep(0.003)
        raise RuntimeError("no answer from Hatari")
    def q(s):
        s.v = int(s.ask("m b $462-$466", rb"00000462: ((?:[0-9A-F]{2} ){4})")[1].replace(b" ", b""), 16); return s.v
    def pos(s):
        b = bytes.fromhex(s.ask("m b $21EC-$21F0", rb"000021EC: ((?:[0-9A-F]{2} ){4})")[1].decode())
        s.p = (b[0] << 8 | b[1], b[2] << 8 | b[3]); return s.p
    def now(s): return s.q() / HZ
    def until(s, t):
        while s.now() < t: time.sleep(0.01)
    def wait(s, sec): s.q(); s.until(s.v / HZ + sec)
    def waitv(s, n):
        v = s.q()
        while s.q() < v + n: pass
    def rel(s, dx, dy): s.xdo("mousemove", 320, 200, "mousemove_relative", "--", dx, dy)
    def move(s, x, y, sec=None):
        s.q(); x0, y0 = s.pos(); t0 = s.v
        d = ((x - x0) ** 2 + (y - y0) ** 2) ** .5
        if sec is None: sec = min(1.2, 0.3 + d / 500) * s.pace
        n = max(1, sec * HZ); sent = (x0, y0)
        for _ in range(3000):
            u = min(1, (s.v - t0) / n); e = u * u * (3 - 2 * u)
            want = (round(x0 + (x - x0) * e), round(y0 + (y - y0) * e / 1))
            if u >= 1:
                s.waitv(3)
                if s.pos() == (x, y): return
                s.rel(max(-60, min(60, x - s.p[0])), max(-60, min(60, y - s.p[1]))); s.waitv(3); continue
            if want != sent:
                s.rel(want[0] - sent[0], want[1] - sent[1]); sent = want
            v = s.v
            while s.q() <= v: pass
        raise RuntimeError(f"pointer stuck at {s.p}, wanted {(x, y)}")
    def click(s, b=1, hold=14):
        s.waitv(14); s.xdo("mousedown", b); s.waitv(hold); s.xdo("mouseup", b); s.waitv(8)
    def c(s, x, y, b=1, sec=None): s.move(x, y, sec); s.click(b)
    def both(s):
        s.waitv(14); s.xdo("mousedown", 3); s.waitv(10); s.xdo("mousedown", 1); s.waitv(12); s.xdo("mouseup", 1); s.waitv(6); s.xdo("mouseup", 3); s.waitv(10)
    def down(s, b=1): s.waitv(10); s.xdo("mousedown", b); s.waitv(10)
    def up(s, b=1): s.waitv(10); s.xdo("mouseup", b); s.waitv(8)
    def key(s, k, hold=5):
        s.xdo("keydown", k); s.waitv(hold); s.xdo("keyup", k); s.waitv(5)
    def type(s, text, gap=5):
        for ch in text:
            if ch.isupper(): s.xdo("keydown", "Shift_L"); s.waitv(2); s.key(ch.lower()); s.xdo("keyup", "Shift_L")
            elif ch == "*": s.xdo("keydown", "Shift_L"); s.waitv(2); s.key("8"); s.xdo("keyup", "Shift_L")
            else: s.key(KEYS.get(ch, ch))
            s.waitv(gap)
    def enter(s, text="", gap=6):
        s.type(text, gap); s.waitv(10); s.key("Return"); s.waitv(20)
    def shot(s, name):
        s.waitv(4); subprocess.run(["import", "-window", "root", str(W / "shots" / f"{name}.png")], env=s.env, check=True)
    def held(s, x, y, sec=None):
        """GeoCAD's scissors and centre tool want a button held for a moment"""
        s.move(x, y, sec); s.wait(.3); s.click(1, 40); s.wait(.4)
    def key_ctrl(s, k):
        s.xdo("keydown", "Control_L"); s.waitv(4); s.key(k); s.xdo("keyup", "Control_L"); s.waitv(6)
    def key_alt(s, k):
        s.xdo("keydown", "Alt_L"); s.waitv(4); s.key(k); s.xdo("keyup", "Alt_L"); s.waitv(6)
    def menu(s, m, x, y, look=0.6):
        """up to the title, the menu drops, to the entry, click"""
        mx, my = MENUS[m]
        s.move(mx, 50); s.move(mx, my, 0.3 * s.pace); s.wait(look); s.move(x, y, 0.5 * s.pace); s.wait(0.25); s.click(); s.wait(0.4)
