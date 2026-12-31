exec(open(__import__('os').path.expanduser('~/work/3d-zeichnen-atari-data/s2/lib.py')).read())
SP,LP=(80,155),(80,139)
BASE=[90,35,0,10,-290,770,130,0]
def key(k):
    d('k:Shift_L+'+k.lower()) if k.isupper() else d('t:'+k); w(1.5)
def view(n): d('home','m:155,9'); w(1.5); d(f'c:160,{107+16*n}'); w(3); d('home','c:300,150'); w(1)
def po(name,exp,before=(),after=()):
    for k in before: key(k)
    got=save(name+'.PO',SP)
    print(name,' '.join(got),'OK' if got==[str(v) for v in exp] else 'EXPECTED %s'%exp,flush=True)
    for k in after: key(k)
def ch(**kw):
    n=dict(zip('al be ga ph xv yv zv mode'.split(),BASE)); n.update(kw); return list(n.values())
load('EMPTY.CRD')
po('DEF',BASE)
po('AL120',ch(al=120),'2','8'); po('AL60',ch(al=60),'8','2'); po('AL95',ch(al=95),['r','2'],['8','R'])
po('BE65',ch(be=65),'4','6'); po('BEM25',ch(be=-25),'66','44'); po('BE395',ch(be=395),'4'*12,'6'*12)
po('GA30',ch(ga=30),'7','9'); po('GAM30',ch(ga=-30),'9','7')
po('PH40',ch(ph=40),'1','3'); po('PHM20',ch(ph=-20),'3','1')
po('XVP',ch(xv=-190),'X','x'); po('YVP',ch(yv=870),'Y','y'); po('ZVP',ch(zv=230),'Z','z')
po('XV10',ch(xv=-280),['d','X'],['x','D'])
for i in (1,2,3,4):
    view(i); po(f'V{i}',ch(mode=i)); view(0)
po('DEF2',BASE); d('s:po_end')
