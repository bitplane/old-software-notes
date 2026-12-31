from lib import *
import importlib.util
spec=importlib.util.spec_from_file_location('it',f'{W}/d2/items.py'); it=importlib.util.module_from_spec(spec); spec.loader.exec_module(it)
boot_to_fm()
JA='c:291,235 w:5'
P={'SHA0':177,'SHA3':346,'SHA5':449}
for i,n in enumerate(['SCALE5','SCALE25','SHA0','SHA3','SHA5']):
    ps=(lambda n=n: it.sheet(P[n],448,it.MM,'1.0')) if n in P else None
    openf(n,i==0,ps,JA if n.startswith('SCALE') else None)
