# run.py MODULE name... : draw each named drawing, save, plot (HP 7475A, fit to page), start a fresh drawing
import sys, os, time, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dl import *
mod = importlib.import_module(sys.argv[1])
for name in sys.argv[2:]:
    t = time.time()
    after = mod.D_[name]()
    shot("d-" + name); save(name); plot(name)
    if after: after()
    fresh()
    print(name, int(time.time() - t), flush=True)
