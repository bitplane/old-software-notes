# reopen.py: after a restart, open every saved drawing and picture it. Title bar is compared with the one seen at save time.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dp import *
P = J + "/pics2"; os.makedirs(P, exist_ok=True)
TITLE = "420x24+56+47"
def crop(src, geo, out="rgb:-"):
    return subprocess.run(["convert", src, "-crop", geo, "+repage", out], capture_output=True, check=True).stdout
def settle():
    last = None
    for i in range(40):
        nap(2.0); shot("now"); cur = crop(SH + "/now.png", "800x450+56+46")
        if cur == last: return
        last = cur
YES = "70x36+62+196"
REF = crop(J + "/pics/rect-40.png", "70x36+9+151")
def asking():
    shot("q"); return crop(SH + "/q.png", YES) == REF
def kill():
    # wait for the requester to appear before answering it, then for it to go
    nap(1.0); M(90, 273, wait=1.0)
    for i in range(60):
        if asking(): break
        nap(0.7)
    else: raise SystemExit("no kill requester")
    for i in range(20):
        at(99, 216, 1, 2.0)
        if not asking(): return
    raise SystemExit("kill requester stays")
pref(166, False)
for name in sys.argv[1:]:
    if os.path.exists(f"{P}/{name}.png"): continue
    M(90, 88, 207, 88, 2.5); reqname(name); mv(900, 640); nap(1.5)
    want = f"{SH}/d-{name}.png"
    for i in range(45):
        shot("now")
        if not os.path.exists(want) or crop(want, TITLE) == crop(SH + "/now.png", TITLE): break
        nap(2.0)
    settle()
    same = os.path.exists(want) and crop(want, TITLE) == crop(SH + "/now.png", TITLE)
    crop(SH + "/now.png", "800x453+53+45", f"{P}/{name}.png")
    print(name, "title-ok" if same else "TITLE?", flush=True)
    kill()
