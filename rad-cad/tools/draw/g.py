exec(open(__file__.replace('g.py','k.py')).read())
def unerase():
    s.menu('Objects','Unerase'); time.sleep(.8); s.press(); time.sleep(.8); s.finish()
def f():
    s.rclick(); s.shut()
    base(); s.shift((150,160),(350,160)); s.lines((100,300),(200,300)); s.erase((350,160)); done('erpair')
    s.clear(); s.lines((100,100),(200,100)); s.lines((100,200),(200,200)); s.menu('Erase','Erase ALL'); time.sleep(.5); print('p',s.prompt()); grab().save(f'{D}/shots/erall_q.png')
    w=[t for t in words(None,(0,16,640,480)) if t[0].startswith('YES')]
    if w: s.pick('YES'); time.sleep(.5)
    s.shut(); s.lines((100,300),(200,300)); done('erall')
    s.clear(); s.lines((200,100),(240,200)); s.spin((220,150),(150,80),(150,220),7); s.cleanup(); s.erase((220,150)); unerase(); done('spuner')
run(f)
