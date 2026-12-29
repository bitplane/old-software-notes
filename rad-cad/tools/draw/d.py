exec(open(__file__.replace('d.py','k.py')).read())
def three():
    s.clear()
    for y in (100,200,300): s.lines((100,y),(200,y))
def unerase(n):
    s.menu('Objects','Unerase'); time.sleep(.8); grab().save(f'{D}/shots/un_{n}_a.png'); print('unerase prompt:',s.prompt())
    s.press(); time.sleep(.8); grab().save(f'{D}/shots/un_{n}_b.png'); print('after:',s.prompt()); s.finish()
def f():
    three(); done('lines3'); s.save('over')
    s.erase((150,300)); done('short'); s.save('over'); print('saved over again')
    s.clear(); s.lines((100,100),(200,100)); s.save('overb0')
    base(); s.shift((150,160),(350,160)); s.save('overb')
    s.clear(); s.lines((100,100),(200,100)); s.save('overb'); shot('overb')
    three(); s.erase((150,100)); unerase('a'); done('uner1')
    base(); s.shift((150,160),(350,160)); s.erase((350,160)); unerase('b'); done('unerpair')
    base(); s.menu('Misc','Num'); time.sleep(.8); grab().save(f'{D}/shots/num_a.png'); print('num prompt:',s.prompt(),words(None,(0,16,640,200)))
run(f)
