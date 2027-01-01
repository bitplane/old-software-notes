import glob, hashlib, sys
from h import *
names = sorted(os.path.basename(f)[:-4] for f in glob.glob(R + "/*.Taq"))
skip = {"set-grid-div", "colours-autocad", "zoom-200", "grid-off"}
names = [n for n in names if n not in skip]
def grab(g): return subprocess.run(["import", "-window", "root", "-crop", g, "rgba:-"], check=True, capture_output=True).stdout
ttl = lambda: grab("420x14+130+63")
whole = lambda: grab("808x652+85+60")
start, stop = int(sys.argv[1]), time.time() + int(sys.argv[2])
for k in range(start, len(names)):
    if time.time() > stop: break
    n = names[k]; before = ttl(); load(n)
    for i in range(20):
        a = whole(); nap(1.0)
        if whole() == a and ttl() != before: break
    else: shot("reopen-fail"); sys.exit("did not open " + n)
    shot("r-" + n)
    holes = {}
    if n.startswith("drill"): holes = {"": (240, 180)}
    if n == "drills-two": holes = {"": (240, 180), "-b": (120, 90)}
    if n == "everything": holes = {"": (240, 120), "-b": (120, 210)}
    for suf, h in holes.items():
        amiga("z"); nap(.6); click(*at(*h), 3); shot("l-" + n + suf); click(104, 68, 1.5)
    print(k, n, hashlib.md5(ttl()).hexdigest()[:8], flush=True)
print("of", len(names))
