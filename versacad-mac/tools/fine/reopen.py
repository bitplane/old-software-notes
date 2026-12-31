from vc import *
sys.stdout.reconfigure(line_buffering=True)
def lines(f): return open(f).read().split("\n")[:-1] if os.path.exists(f) else []
only=sys.argv[1:]; done=set(lines("done.txt")); tried=lines("tried.txt")
names=[n for n in sorted(os.listdir(f"{W}/../fin2")) if n!="library" and n not in done and tried.count(n)<2 and (not only or n in only)]
print(len(names),"to do")
if not names: sys.exit(0)
key("Return",1); click(599,51,.6); cmd("o",3); t("versacad"); cmd("o",3); launch(16); shot("boot")
FIT={"line-negative","line-large","circle-exploded","rect-circular","dim-angular-cw","dim-datum","view-zoomed","line-mirrored","everything","rect-scaled2"}
for n in names:
    cmd("o",1.6); shot("od"); t(n,.02); time.sleep(.3); key("Return",2.6)
    if see("ask"): click(192,153,2.5)
    if n in FIT: key("shift+4",1.5)
    arrow(); click(560,415,.8); shot("re_"+n)
    menu(67,67,91,.3,.3)
    try:
        wait("save"); click(240,275,.3); t(n+".pict",.02); shot("pd"); key("Return",2.2)
        if see("save"): shot("pf_"+n); print(n,"PICT?")
    except Lost as e: print(n,"FAILED",e); open("tried.txt","a").write(n+"\n"); shot("rf_"+n); sys.exit(3)
    open("done.txt","a").write(n+"\n"); print(n)
