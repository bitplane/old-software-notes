#!/usr/bin/env python3
"""Drive MicroCAD on :298 with a gliding pointer.  Coordinates are program pixels (640x480).
Commands (one per argument):  i:NAME[,r] click icon   m:X,Y glide   c / r click   g:X1,Y1,X2,Y2[,3] drag
  d/u D/U button down/up   h:SEC H:SEC hold   k:KEY  t:TEXT  w:SEC  s:NAME shot"""
import os, sys, subprocess, time, math
os.environ["DISPLAY"] = ":298"
B = __import__("os").path.expanduser("~/work/micro-cad")
OX, OY = 80, 100
names = ["line","hv","circle","rect","cube","text","fill","pattern","linetype","semi","clone","move","erase","find",
         "color0","color1","color2","color3","grid","overlay","spin","tilt","roll","normal","persp","zoom",
         "windows","axis","print","portfolio","info","dos"]
IC = {n: (12 if i % 2 == 0 else 44, 12 + 30 * (i // 2)) for i, n in enumerate(names)}
STATE = B + "/pointer"
PRESSES = []
def x(*a): subprocess.run(["timeout", "20", "xdotool", *map(str, a)], check=True)
def where():
    try: return tuple(map(float, open(STATE).read().split()))
    except OSError: return (320.0, 240.0)
def glide(px, py, speed=520.0):
    sx, sy = where(); d = math.hypot(px - sx, py - sy)
    if d > 0.5:
        T = min(1.1, max(0.25, d / speed)); t0 = time.time()
        while True:
            f = min(1.0, (time.time() - t0) / T); e = f * f * (3 - 2 * f)
            x("mousemove", round(sx + (px - sx) * e) + OX, round(sy + (py - sy) * e) + OY)
            if f >= 1: break
            time.sleep(0.012)
    open(STATE, "w").write(f"{px} {py}")
    time.sleep(0.12)
def press(b, dur=0.22):
    PRESSES.append([time.time(), b]); x("mousedown", b); time.sleep(dur); x("mouseup", b); time.sleep(0.3)
def act(a):
    k, _, v = a.partition(":")
    if k == "i":
        n, _, btn = v.partition(","); glide(*IC[n]); press(3 if btn == "r" else 1)
    elif k == "m": glide(*map(float, v.split(",")))
    elif k == "c": press(1)
    elif k == "r": press(3)
    elif k == "h": press(1, float(v))
    elif k == "H": press(3, float(v))
    elif k == "g":
        p = v.split(","); b = int(p[4]) if len(p) > 4 else 1
        x1, y1, x2, y2 = map(float, p[:4]); glide(x1, y1); x("mousedown", b); time.sleep(0.25)
        glide(x2, y2, 300.0); time.sleep(0.2); x("mouseup", b); time.sleep(0.35)
    elif k in ("d", "D"): x("mousedown", 1 if k == "d" else 3); time.sleep(0.25)
    elif k in ("u", "U"): x("mouseup", 1 if k == "u" else 3); time.sleep(0.35)
    elif k == "k": x("key", v); time.sleep(0.2)
    elif k == "t":
        for ch in v:
            x("type", "--delay", "0", ch); time.sleep(0.14)
        time.sleep(0.3)
    elif k == "w": time.sleep(float(v))
    elif k == "s":
        subprocess.run(["timeout", "20", "import", "-window", "root", "-crop", f"640x480+{OX}+{OY}", "+repage", f"{B}/shots/{v}.png"], check=True)
    else: raise SystemExit("bad action " + a)
if __name__ == "__main__":
    for a in sys.argv[1:]: act(a)
