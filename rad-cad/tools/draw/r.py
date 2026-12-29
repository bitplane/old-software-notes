exec(open(__file__.replace('r.py','k.py')).read())
NAMES='base mov movuu movcopy numpt scu scd rz90 rzm90 rz360 rx60 ry60 cir cirfin sp spcopy spclean spmov spsca spry30 sprx30 sprxy sprxz spuner offbase off lines3 short uner1 unerpair erpair erall egavga cgavga mergega'.split()
def f():
    s.start()
    base(); s.save('base2')
    for n in ['base2']+NAMES:
        s.clear(); s.load(n); shot('r_'+n)
        if n in ('spcopy','off','egavga','spmov'): s.save('rt'+n[:6])
        print(n,flush=True)
run(f)
