#!/usr/bin/env python3
"""Hands and eyes on display :336. Also usable as: live.py 'c X Y' 'd X Y' 'k ctrl+s' 't text' 'drag X Y X2 Y2 [button]' 'w 2' 's NAME'"""
import mmap, os, re, struct, subprocess as sp, sys, time
import numpy as np
from PIL import Image
os.environ["DISPLAY"] = ":336"
HOME = os.path.expanduser("~/work/inquire-design")
_f = open(HOME + "/fb/Xvfb_screen0", "rb"); _m = mmap.mmap(_f.fileno(), 0, prot=mmap.PROT_READ)
_h = struct.unpack(">25I", _m[:100]); _off = _h[0] + _h[19] * 12; W, H, BPL = _h[4], _h[5], _h[12]
def x(*a): return sp.run(["xdotool", *map(str, a)], capture_output=True, text=True).stdout.strip()
def grab():
    a = np.frombuffer(_m, np.uint8, BPL * H, _off).reshape(H, BPL)[:, :W * 4].reshape(H, W, 4)
    return a[:, :, 2::-1].copy()
def settle(quiet=.35, limit=6, least=.15):
    time.sleep(least); last = grab(); t = t0 = time.monotonic()
    while time.monotonic() - t < quiet and time.monotonic() - t0 < limit:
        time.sleep(.05); n = grab()
        if (n != last).sum() > 60: t = time.monotonic()
        last = n
    return last
def reminder():
    ids = x("search", "--onlyvisible", "--name", "Reminder").split()
    return ids[-1] if ids else None
def dismiss():
    """press Continue on the registration reminder; its two buttons swap places, so go by the width of the label"""
    n = 0
    while (w := reminder()):
        time.sleep(.3); gx, gy = geom(w)[:2]; a = grab()[gy + 86:gy + 97, gx + 24:gx + 119].max(2)
        dark = np.where((a < 90).any(0))[0]; left = dark[-1] - dark[0] < 50
        x("mousemove", gx + (71 if left else 197), gy + 91); time.sleep(.25); x("mousedown", 1); time.sleep(.12); x("mouseup", 1); time.sleep(.8); n += 1
        print("reminder dismissed, Continue was", "left" if left else "right", flush=True)
        if n > 5: raise RuntimeError("reminder stays")
    return n
def geom(w):
    return tuple(int(v) for v in re.findall(r"(?:X|Y|WIDTH|HEIGHT)=(-?\d+)", x("getwindowgeometry", "--shell", w)))
def save(img, path): Image.fromarray(img).save(path)
if __name__ == "__main__":
    for a in sys.argv[1:]:
        dismiss()
        op, *r = a.split()
        if op == "c": x("mousemove", *r[:2]); time.sleep(.25); x("mousedown", r[2] if len(r) > 2 else 1); time.sleep(.12); x("mouseup", r[2] if len(r) > 2 else 1); settle()
        elif op == "d": x("mousemove", *r); time.sleep(.2); x("click", "--repeat", 2, "--delay", 110, 1); settle()
        elif op == "m": x("mousemove", *r); settle()
        elif op == "k": x("key", *r); settle()
        elif op == "t": x("type", "--delay", 60, a[2:]); settle()
        elif op == "drag":
            x0, y0, x1, y1 = map(int, r[:4]); b = r[4] if len(r) > 4 else 1
            x("mousemove", x0, y0); time.sleep(.3); x("mousedown", b); time.sleep(.2)
            for i in range(1, 21): x("mousemove", round(x0 + (x1 - x0) * i / 20), round(y0 + (y1 - y0) * i / 20)); time.sleep(.06)
            time.sleep(.4); x("mouseup", b); settle()
        elif op == "ins":
            for n in r:
                dismiss(); x("key", "alt+t"); settle(); x("key", "h"); settle(.6); x("mousemove", 262, 90, "click", 1); settle()
                x("key", "--delay", 60, *["Down"] * int(n)); settle(.5); x("mousemove", 321, 441); time.sleep(.2); x("mousedown", 1); time.sleep(.1); x("mouseup", 1); settle(.8, 12)
        elif op == "f":   # f TOOLX v1 v2 v3 : scale (89), move (25), rotate (57) with typed values, then the green arrow
            def cl(a, b, n=1): x("mousemove", a, b); time.sleep(.2); x("click", "--repeat", n, "--delay", 110, 1); settle()
            cl(r[0], 334)
            for cx, v in zip((194, 278, 362), r[1:]):
                if v != "-": cl(cx, 99, 2); x("type", "--delay", 50, v); settle(.2); x("key", "Tab"); settle()
            if len(r) > 4: save(settle(), f"{HOME}/shots/{r[4]}.png")
            cl(570, 62)
        elif op == "zoom":
            x0, y0, y1 = map(int, r); x("mousemove", x0, y0); time.sleep(.2); x("keydown", "ctrl"); x("mousedown", 2); time.sleep(.2)
            for i in range(1, 31): x("mousemove", x0, round(y0 + (y1 - y0) * i / 30)); time.sleep(.05)
            time.sleep(.5); x("mouseup", 2); x("keyup", "ctrl"); settle()
        elif op == "prop":   # prop NAME column row : name and palette colour in Properties
            x("key", "ctrl+t"); settle(.6); x("type", "--delay", 50, r[0].replace("_", " ")); settle()
            for a, b in ((591, 227), (534 + 20 * int(r[1]), 252 + 20 * int(r[2])), (383, 445)):
                x("mousemove", a, b); time.sleep(.2); x("click", 1); settle(.5)
        elif op == "w": time.sleep(float(r[0]))
        elif op == "s": save(settle(), f"{HOME}/shots/{r[0]}.png")
        elif op == "full":
            w = x("search", "--onlyvisible", "--name", " Inquire Design$").split()[-1]
            x("windowsize", w, 890, 492); x("windowmove", w, 0, 20); time.sleep(1); x("windowsize", w, 890, 492); settle()
        elif op == "win": print(sp.run("for i in $(xdotool search --onlyvisible --name .); do echo $i $(xdotool getwindowname $i) $(xdotool getwindowgeometry $i|tr -d '\\n'); done", shell=True, capture_output=True, text=True).stdout)
