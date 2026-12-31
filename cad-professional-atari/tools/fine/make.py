from lib import *
import importlib.util
spec=importlib.util.spec_from_file_location('it',f'{W}/d2/items.py'); it=importlib.util.module_from_spec(spec); spec.loader.exec_module(it)
boot(); do('c:166,391 w:2')
for n in open(f'{W}/d2/list').read().split():
    try:
        clear(); r=getattr(it,n.replace('-','_'))(); do(f'w:.5 s:m-{n}'); saveas(n)
        if r: do(r)
    except Exception as e: print(n,'ERR',e,flush=True)
