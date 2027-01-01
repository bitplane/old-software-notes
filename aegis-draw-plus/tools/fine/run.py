# run.py MODULE name... : draw each named drawing, save, plot (HP 7475A fit), start a fresh drawing
import sys, os, time, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dp import *
mod = importlib.import_module(sys.argv[1])
pref(166, False)
for name in sys.argv[2:]:
    t = time.time()
    after = mod.D_[name]()
    save(name); shot("d-" + name); plot(name)
    if after: after()
    fresh()
    print(name, int(time.time() - t), flush=True)
