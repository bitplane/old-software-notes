import sys,os; sys.path.insert(0,os.path.expanduser('~/work/megacad/fine')); from mc import *
def grab(n):
    move(500,752); nap(.5); shot('ttl_'+n,'420x22+0+1'); shot('scr_'+n,'932x672+91+61'); print(n,flush=True)
for n in sys.argv[1:]:
    if n.endswith('.MAC'):
        home(); men('mak','load'); waitbox(t=1.5); nap(.4); typ('C:\\F\\'+n); key('Return'); nap(1.2)
        if boxopen(): shot('lost'); raise SystemExit('box after load '+n)
        grab(n[:-4]+'_mac')
    else: opendwg(n+'.PRT'); grab(n)
