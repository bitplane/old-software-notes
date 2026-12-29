from lib import *
os.environ['COUNTRY']='de'; os.environ['KEYMAP']=W+'/my/keymap.txt'
def uml():
    text(size=3); tool('text'); do('k:space','w:1.2','k:Escape')
    do('k:apostrophe','k:semicolon','k:bracketleft','k:space','k:Shift_L+apostrophe','k:Shift_L+semicolon','k:Shift_L+bracketleft','k:space','k:minus','k:space','k:Shift_L+3')
    shot('uml_t'); do('k:Return','w:.8'); put0(2000,1500)
make('UMLAUT',uml)
del os.environ['COUNTRY']; del os.environ['KEYMAP']
def foto():
    line(); tool('box'); put(500,500,2500,1500); none(); tool('circle'); put(4000,1500,4800,1500); none()
    line(0,0,0,1); tool('line'); put(1000,2000,5000,2500)
make('FOTO01',foto)
def photo(row,name):
    do('i:X,1','w:1','c:317,175','w:.2','c:317,%d'%row,'w:.2','k:Return','w:2','k:Escape','t:'+name,'w:.3','k:Return','w:4')
none(); photo(236,'FOTO01.PI3'); none(); photo(217,'FOTO01.DOO'); none(); photo(254,'FOTO01.NEO'); none(); shot('after')
