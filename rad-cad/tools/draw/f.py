exec(open(__file__.replace('f.py','k.py')).read())
def f():
    s.press(3); time.sleep(.5); s.press(3); time.sleep(.5); s.shut()
    base(); s.shift((150,160),(350,160)); s.save('aaa')
    s.clear(); s.lines((100,100),(200,100)); s.menu('File','Save'); time.sleep(.6); s.pick('AAA'); time.sleep(1.2); print('after click:',s.prompt()); s.shut(); shot('aaa')
    for n in ('ega','cgat'):
        s.clear(); s.load(n); done(n[:3]+'vga')
    base(); s.load('ega','Merge'); done('mergega')
run(f)
