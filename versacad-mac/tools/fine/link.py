# link.py : start VersaLINK on a fresh desktop and write DXF, IGES and ASCII for every drawing still to do; leave with 3 at the first trouble
from vc import *
from collections import Counter
sys.stdout.reconfigure(line_buffering=True)
def lines(f): return open(f).read().split("\n")[:-1] if os.path.exists(f) else []
def add(f,s): open(f,"a").write(s+"\n")
only=sys.argv[1:]
names=[n for n in sorted(os.listdir(f"{W}/../fin2")) if n!="library" and (not only or n in only)]
done=set(lines(W+"/../linkdone.txt")); tried=Counter(lines(W+"/../linktried.txt"))
todo=[(n,k,e) for n in names for k,e in (("5","dxf"),("3","igs"),("1","txt")) if f"{n}.{e}" not in done and tried[f"{n}.{e}"]<2]
if W.endswith("i4"): todo.reverse()
print(len(todo),"to do")
if not todo: sys.exit(0)
key("Return",1); click(599,51,.6); cmd("o",3); t("versacad"); cmd("o",3); t("versalink"); cmd("o",8); shot("lb")
def ready():
    t0=time.time()
    while time.time()-t0<60:
        if sum(v<60 for v in grab().convert("L").crop((126,4,170,18)).tobytes())>60: return
        time.sleep(.15)
    raise Lost("busy")
for n,k,e in todo:
    if f"{n}.{e}" in lines(W+"/../linkdone.txt"): continue
    try:
        cmd(k,.2)
        try: wait("open")
        except Lost: time.sleep(5); cmd(k,.2); wait("open")
        time.sleep(.3); t(n,.02); time.sleep(.4); shot("ls")
        key("Return",.3); wait("xfer"); time.sleep(.2); t(n+"."+e,.02); key("Return",.3); wait("xfer",False); time.sleep(.6); ready()
        add(W+"/../linkdone.txt",f"{n}.{e}")
    except Lost as x:
        add(W+"/../linktried.txt",f"{n}.{e}"); shot(f"lf_{n}.{e}"); print(n,e,"FAILED",x); time.sleep(3); sys.exit(3)
print("all done"); time.sleep(4)
