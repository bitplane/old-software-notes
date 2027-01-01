import sys,os; sys.path.insert(0,os.path.expanduser('~/work/megacad/fine')); from mc import *
def out(n): typ(f'C:\\F\\{n}.PLT'); key('Return'); nap(2); print(n,os.path.exists(f'{C}/F/{n}.PLT'),flush=True); shot('plt_'+n)
out('circle')
for n in sys.argv[1:]:
    click(30,184); nap(1); click(512,420); nap(1); key('Return'); nap(.8); shot('del_'+n); key('Escape'); nap(.5)
    click(25,37); nap(1); move(62,62); nap(.3); click(62,62); nap(1.5); typ(f'C:\\F\\{n}.PRT'); key('Return'); nap(1.5)
    click(30,78); nap(1.5); key('Return'); nap(1.2); click(206,126); nap(1); click(512,420); nap(1.5)
    click(30,388); nap(2); click(426,384); nap(1.5); out(n)
