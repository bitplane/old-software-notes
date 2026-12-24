def show(q=''): print(q,'|',s.say(),'|',s.menu()[:14],where() and where()[2],flush=True)
def new(n):
    s.open(new=n); s.switch('ortholong',False)
def dm(*a,**k):
    s.dim(*a,**k); print(a,k)
    for q in s.asked: print('    ',q,flush=True)
def con(*p):
    for q in p:
        if '\\' in q: s.at(q)
        else: s.pick(q)
        time.sleep(.45)
def step(n): print(n,'|',s.say(),'|',s.menu()[:3],where() and where()[2],flush=True)
def both(name): s.export('ascii',name.upper()+'.ASC',which=name); s.export('binary',name.upper()+'.DIN',which=name); print('exported',name,flush=True)
