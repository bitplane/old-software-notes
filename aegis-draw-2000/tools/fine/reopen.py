# reopen.py NAME...: after a restart, open each drawing again from Drawings, Full Display, take the picture
import sys, os, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dl import *
PIC = J + "/pictures"; os.makedirs(PIC, exist_ok=True)
for name in sys.argv[1:]:
    t = time.time()
    slow = 10 if "many" in name else 0
    M(120, 81, 240, 81, wait=1.8); field(600, 200, name); at(355, 258, 1, 2.5 + slow)
    M(420, 79, wait=2.5 + slow); mv(960, 700); nap(.5)
    subprocess.run(["import", "-window", "root", "-crop", "856x510+84+42", "+repage", "-dither", "None", "-colors", "48", f"PNG8:{PIC}/{name}.png"], check=True)
    fresh()
    print(name, int(time.time() - t), flush=True)
