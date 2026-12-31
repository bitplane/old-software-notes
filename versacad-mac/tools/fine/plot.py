from vc import *
sys.stdout.reconfigure(line_buffering=True)
def idle():
    time.sleep(1.5); t0=time.time()
    while see("plot"):
        time.sleep(1)
        if time.time()-t0>400: raise Lost("plot")
    time.sleep(1.5)
idle(); shot("i0")
if see("save"): click(328,226,1)
for n in sys.argv[1:]:
    cmd("o",2); t(n,.02); time.sleep(.4); key("Return",3.5)
    if see("ask"): click(192,153,3)
    shot("po_"+n); cmd("apostrophe",2.5); key("Return",3); t(n+".hpgl",.02); shot("p_"+n); key("Return",1.5)
    if not see("plot"): shot("pq_"+n)
    idle(); shot("pz_"+n); print(n)
