"""After a restart: open every drawing again, picture of each in pics/, list in reopen.log. reopen.py [name ...]"""
from drv import *
names = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(D) if f.endswith(".tgc") and not f.startswith("t-"))
os.makedirs(W + "/pics", exist_ok=True)
for n in names:
    if os.path.exists(f"{W}/pics/{n}.png"): continue
    for k in range(3):
        key("Escape", "Escape", "ctrl+o")
        try:
            wait("Open"); time.sleep(.2); key("End", "shift+Home"); typ(n + ".tgc"); key("Return"); wait(f"TigerCad - [{n}.tgc]"); time.sleep(.3)
            xdo("mousemove", 1000, 57); key("z"); time.sleep(.3); click(41, 57); xdo("mousemove", 1000, 57); time.sleep(.3)
            key("x"); wait("Input"); typ("0 0"); key("Return"); main(); key("Escape", "Escape"); time.sleep(.3)
            subprocess.run(["import", "-window", "root", "-crop", "1020x676+2+71", "+repage", "-colors", "16", f"{W}/pics/{n}.png"])
            print("opened", n, flush=True); close(); break
        except Exception as e:
            print("FAIL", n, e, flush=True); grab("O_" + n)
            for i in range(4):
                if "TigerCad - [" in focus(): break
                key("Escape"); time.sleep(.3)
print("END")
