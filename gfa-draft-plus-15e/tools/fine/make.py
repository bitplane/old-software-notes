"""make.py NAME...  : make each drawing of recipes.py as NAME.000 (+.PLT), with a picture WORK/shots/made/NAME.png"""
import sys, shutil; sys.path.insert(0, __file__.rsplit('/',1)[0])
from g import *
import recipes
def plot():
    menu('File',156,1.5); click(315,240,w=2.5)
(W/'shots/made').mkdir(exist_ok=True)
quit(); start('ZZ.000')
for n in sys.argv[1:]:
    rec = recipes.R[n]
    assert not (W/'st'/(n+'.000')).exists(), n+' exists'
    read(n+'.000')
    rec()
    park(); shot('made/'+n, .8)
    save()
    
    print(n, (W/'st'/(n+'.000')).exists(), flush=True)
quit()
