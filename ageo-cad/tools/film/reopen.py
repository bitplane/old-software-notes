import os, sys
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "take.py")).read().split("for section in sys.argv[1:]:")[0]
exec(src)
section = "reopen"
here[:] = [500, 600]
menu(118, (118, 89), tag="load"); time.sleep(4)
click(347, 230, after=False); amiga("x"); typ("Results:"); key("Return"); time.sleep(4)
click(347, 256, after=False); amiga("x"); typ("charger.Taq"); key("Return"); time.sleep(3)
click(136, 283, after=False); time.sleep(10); raw(900, 700); time.sleep(3); grab().crop((50, 24, 974, 744)).save(CAP + "/reopened.png")
