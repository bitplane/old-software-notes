from lib import *
import importlib.util
spec=importlib.util.spec_from_file_location('it',f'{W}/d2/items.py'); it=importlib.util.module_from_spec(spec); spec.loader.exec_module(it)
boot_to_fm()
P={'SHA0':177,'SHA3':346,'SHA5':449}
def pre(n): return (lambda: it.sheet(P[n],448,it.MM,'1.0')) if n in P else None
last=None
for i,n in enumerate(open(f'{W}/d2/list').read().split()):
    ps=pre(n)
    if not ps and last in P: ps=lambda: it.sheet(398,448,it.MM,'1.0')
    openf(n,i==0,ps); last=n
