#!/usr/bin/env python3
"""drv.py INSTANCE CMD ... : drive one Basilisk II (instance N = folder iN, display 395+N). Runs in the box.
 boot | make NAME... | open NAME... | do ACTION... | stop"""
import subprocess as sp, sys, os, time, signal, shutil
J = os.path.expanduser("~/work/minicad-mac-1"); N = int(sys.argv[1]); I = "%s/i%d" % (J, N); X = I + "/xfer"; DISP = ":%d" % (395 + N)
SHOP = "${OLDCAD_DATA:-..}"; os.environ["DISPLAY"] = DISP
OX, OY = 191, 133
def xd(*a): sp.run(["xdotool"] + [str(i) for i in a], check=False)
def geom():
    global OX, OY
    for l in sp.run(["xwininfo", "-root", "-tree"], capture_output=True, text=True).stdout.splitlines():
        if '"Basilisk II"' in l: _, a, b = l.split()[-1].split("+"); OX, OY = int(a), int(b)
def mv(x, y, s=.12): xd("mousemove", x + OX, y + OY); time.sleep(s)
def down(): xd("mousedown", 1); time.sleep(.12)
def up(): xd("mouseup", 1); time.sleep(.12)
def click(x, y): mv(x, y); down(); up()
def dbl(x, y): mv(x, y); xd("click", "--repeat", 2, "--delay", 200, 1); time.sleep(.2)
def drag(x, y, x2, y2): mv(x, y); down(); mv((x + x2) // 2, (y + y2) // 2, .2); mv(x2, y2, .3); up()
def key(k): xd("key", "--delay", 60, k); time.sleep(.12)
def cmd(k): xd("keydown", "Alt_L"); time.sleep(.1); xd("key", "--delay", 60, k); time.sleep(.1); xd("keyup", "Alt_L"); time.sleep(.12)
def typ(s): xd("type", "--delay", 55, "--", s); time.sleep(.15)
def mi(x, i): mv(x, 9); down(); mv(x, 26); mv(x, 12 + 16 * i); mv(x + 3, 12 + 16 * i, .25); up()
def ms(x, i, x2, j):
    mv(x, 9); down(); mv(x, 26); mv(x, 12 + 16 * i); mv(x + 3, 12 + 16 * i, .7); mv(x2, 12 + 16 * i, .2); mv(x2, 12 + 16 * (i + j - 1), .25); up()
def raw(w, h, x, y): return sp.run(["import", "-window", "root", "-crop", "%dx%d+%d+%d" % (w, h, x + OX, y + OY), "-depth", "8", "gray:-"], capture_output=True).stdout
def dialog(): return len(set(raw(40, 10, 60, 28))) <= 1          # the title bar has no stripes: a dialog is up
def wait(want, t=8, why=""):
    e = time.time() + t
    while time.time() < e:
        if dialog() == want: time.sleep(.25); return True
        time.sleep(.15)
    print("  timeout: %s" % why, flush=True); return False
def shot(n): sp.run(["import", "-window", "root", "-crop", "640x480+%d+%d" % (OX, OY), "+repage", "%s/shots/%s.png" % (J, n)])
def wfile(p, t=6):
    e = time.time() + t; last = -1
    while time.time() < e:
        z = os.path.getsize(p) if os.path.exists(p) else -1
        if z > 0 and z == last: return True
        last = z; time.sleep(.25)
    return False
def act(a):
    if a.startswith("slow:"):                    # click after the pointer has come to rest there
        x, y = map(int, a[5:].split(",")); mv(x - 3, y, .5); mv(x, y, 1); down(); time.sleep(.2); up(); return time.sleep(.8)
    k, _, v = a.partition(":"); p = v.split(",")
    q = lambda: [int(i) for i in p]
    {"c": lambda: click(*q()), "dbl": lambda: dbl(*q()), "drag": lambda: drag(*q()), "mi": lambda: mi(*q()), "ms": lambda: ms(*q()), "m": lambda: mv(*q()),
     "down": lambda: (mv(*q()), down()), "up": up, "k": lambda: key(v), "cmd": lambda: cmd(v), "t": lambda: typ(v), "s": lambda: time.sleep(float(v)), "shot": lambda: shot(v),
     "kd": lambda: xd("keydown", v), "ku": lambda: xd("keyup", v)}[k]()
    time.sleep(.1)
def boot():
    stop(); os.makedirs(X, exist_ok=True); os.makedirs(I + "/emu", exist_ok=True); shutil.copy(J + "/emu/ready.dsk", I + "/emu/boot.dsk")
    p = open(J + "/emu/prefs").read().replace(J + "/emu/boot.dsk", I + "/emu/boot.dsk").replace(J + "/xfer", X); open(I + "/emu/prefs", "w").write(p)
    dn = dict(stdin=sp.DEVNULL, stdout=open(I + "/emu/log", "w"), stderr=sp.STDOUT, start_new_session=True); pids = []
    if not os.path.exists("/tmp/.X11-unix/X%d" % (395 + N)): pids.append(sp.Popen(["Xvfb", DISP, "-screen", "0", "1024x768x24", "-nolisten", "tcp"], **dn).pid); time.sleep(2)
    pids.append(sp.Popen(["openbox"], **dn).pid); time.sleep(1)
    pids.append(sp.Popen([SHOP + "/tools/sandbox", "--display", str(395 + N), J, "--", "env", "SDL_VIDEODRIVER=x11", "SDL_RENDER_DRIVER=software", "APPIMAGE=%s/dl/BasiliskII-x86_64.AppImage" % J,
        "XDG_CACHE_HOME=%s/emu/cache" % I, "dbus-run-session", "--", J + "/emu/b2/AppRun", "--config", I + "/emu/prefs"], **dn).pid)
    open(I + "/pids", "w").write("\n".join(map(str, pids))); time.sleep(float(os.environ.get("WAIT", 28))); geom()
    for a in ["c:599,66", "cmd:o", "s:2.5", "t:MiniCAD", "s:.7", "cmd:o", "s:4", "c:178,191", "cmd:o", "s:9"]: act(a)
    mi(52, 1); time.sleep(1.5); mi(52, 2); wait(True); cmd("d"); time.sleep(1); typ("Unix"); time.sleep(.7); key("Return"); time.sleep(1.2); cmd("period"); wait(False); shot("boot%d" % N)
def tree(p):
    o = sp.run(["ps", "-o", "pid=", "--ppid", str(p)], capture_output=True, text=True).stdout.split(); r = [int(p)]
    for c in o: r += tree(c)
    return r
def stop():
    if not os.path.exists(I + "/pids"): return
    for p in open(I + "/pids").read().split()[::-1]:
        for c in tree(p):
            try: os.kill(c, signal.SIGKILL)
            except ProcessLookupError: pass
    for f in ("/tmp/.X11-unix/X%d" % (395 + N), "/tmp/.X%d-lock" % (395 + N)):        # ours: this Xvfb was just killed
        if os.path.exists(f): os.remove(f)
    os.remove(I + "/pids"); time.sleep(1)
def close():
    cmd("w"); time.sleep(1)
    if dialog(): click(235, 197); wait(False, why="close")
    time.sleep(.3)
def export(n, sub, ext):
    for q in ("", "/.rsrc", "/.finf"):
        if os.path.exists(X + q + "/" + n + ext): os.remove(X + q + "/" + n + ext)
    ms(52, 10, 180, sub); wait(True, 10, "export dialog " + ext); typ(n + ext); key("Return"); ok = wfile(X + "/" + n + ext); wait(False, why="after export"); return ok
def make(n):
    geom()
    t = time.time(); shutil.copy("%s/src/%s.txt" % (J, n), X + "/s.txt"); eo = X + "/Error Output"
    if os.path.exists(eo): os.remove(eo)
    mi(52, 1); time.sleep(1); ms(52, 9, 180, 3); wait(True, 10, "import dialog"); typ("s.txt"); key("Return"); time.sleep(2 + 6 * ("many" in n)); shot("I_" + n); err = False
    if dialog():
        err = True; os.makedirs(J + "/err", exist_ok=True); key("Return"); time.sleep(1)
        for _ in range(4):
            if dialog(): key("Return"); time.sleep(1)
        if os.path.exists(eo): shutil.copy(eo, "%s/err/%s.txt" % (J, n))
        shot("E_" + n)
    p = "%s/post/%s" % (J, n)
    if os.path.exists(p):
        for a in open(p).read().split("\n"):
            if a.strip(): act(a)
        shot("P_" + n)
    for q in ("", "/.rsrc", "/.finf"):
        if os.path.exists(X + q + "/" + n): os.remove(X + q + "/" + n)
    mi(52, 6); wait(True, 10, "save dialog"); typ(n); key("Return"); a = wfile(X + "/" + n); wait(False, why="after save"); b = export(n, 2, ".t"); c = export(n, 1, ".p"); shot("S_" + n); close()
    o = "%s/out" % J; os.makedirs(o, exist_ok=True)
    if a and b and c: sp.run([sys.executable, "-I", J + "/scripts/pack.py", X, n, o])
    print("%s %s %s %s %s %.0fs" % ("ERR" if err else "ok ", n, a, b, c, time.time() - t), flush=True); return a and b and c
def opn(n):
    geom(); t0 = raw(260, 12, 190, 20)
    mi(52, 2)
    if not wait(True, 10, "open dialog"): return False
    typ(n); time.sleep(.3); key("Return"); time.sleep(3); d = dialog()
    for _ in range(12):
        if d or raw(260, 12, 190, 20) != t0: break
        time.sleep(.5); d = dialog()
    time.sleep(.7); shot("R_" + n)
    if d or raw(260, 12, 190, 20) == t0: key("Return"); time.sleep(1); print("DIALOG " + n, flush=True); return False
    close(); print("opened " + n, flush=True); return raw(260, 12, 190, 20) == t0 or wait(False, 5, "after close")
c, a = sys.argv[2], sys.argv[3:]
if c != "boot" and c != "stop": geom()
if c == "boot": boot()
elif c == "stop": stop()
elif c == "do":
    for i in a: act(i)
elif c in ("make", "open"):
    if a and a[0].startswith("@"): k, m = map(int, a[0][1:].split("/")); a = [l for l in open(J + "/list").read().split()][k::m]
    k = 0
    for n in a:
        for _ in range(3):
            if k >= 40: boot(); k = 0
            k += 1
            if (make if c == "make" else opn)(n): break
            k = 99
