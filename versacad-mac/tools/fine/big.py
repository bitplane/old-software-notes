from vc import *
sys.stdout.reconfigure(line_buffering=True)
if "BOOT" in sys.argv:
    key("Return",1); click(599,51,.6); cmd("o",3); t("versacad"); cmd("o",3); t("versalink"); cmd("o",8)
if "RESET" in sys.argv: key("Return",1.5); click(332,229,1.5); key("Return",1); shot("rs")
for a in sys.argv[1:]:
    if a in("BOOT","RESET"): continue
    n,e=a.split("."); cmd({"dxf":"5","igs":"3","txt":"1"}[e],3); t(n,.02); time.sleep(.5); key("Return",3); shot("b0_"+a); t("x"+a,.02); key("Return",3)
    if see("repl"): click(288,210,2)
    shot("b1_"+a)
    for i in range(300):
        time.sleep(3)
        g=grab().convert("L").crop((420,212,462,232)).tobytes()   # white while the progress box is up, grey desktop pattern after
        if sum(v>240 for v in g)<700: break
    shot("b2_"+a); print(a,i*3+3,"s")
