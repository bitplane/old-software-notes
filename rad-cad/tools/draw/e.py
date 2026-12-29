exec(open(__file__.replace('e.py','k.py')).read())
def f():
    s.rclick(); time.sleep(.5); s.shut(); base(); s.menu('Misc','Num'); time.sleep(.6); s.at((150,100)); time.sleep(.8); grab().save(f'{D}/shots/num_b.png'); print('after pick:',s.prompt()); s.finish(); done('numpt')
    s.clear(); s.lines((100,100),(200,100)); s.lines((100,200),(200,200)); s.menu('File','Save'); time.sleep(.6); grab().save(f'{D}/shots/flist.png')
    w=words(None,(0,16,640,460)); print(w)
    t=[x for x in w if x[0].upper().startswith('OVERB.')]
    if t: s.click(t[0][1]+12,t[0][2]+4); time.sleep(1); grab().save(f'{D}/shots/flist2.png'); print('clicked',s.prompt()); s.shut()
    for n in ('ega','cgat'):
        s.clear(); s.load(n); done(n+'vga')
    base(); s.load('ega','Merge'); done('mergega')
run(f)
