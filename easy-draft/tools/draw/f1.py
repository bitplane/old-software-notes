s.start(); im=grab(); 
for n in 'paint lines colors circles arcs walls empty joined text erased objects turned hidden detail wide deck floor'.split():
    s.load(n); s.ref(n); print(n,s.box(),flush=True)
s.option('DISK'); s.asks(); grab(720).save(D+'/shots/ref-menu-disk.png'); s.tap(3); time.sleep(1); s.ready()
s.option('OBJECT'); s.asks(); grab(720).save(D+'/shots/ref-menu-object.png'); s.tap(3); time.sleep(1); s.ready()
s.option('SETT'); s.asks(); grab(720).save(D+'/shots/ref-menu-settings.png'); s.tap(3); time.sleep(1); s.ready()
s.option('WALLS'); s.asks(); grab(720).save(D+'/shots/ref-menu-walls.png'); s.tap(3); time.sleep(1); s.ready()
s.option('PRINT'); s.asks(); grab(720).save(D+'/shots/ref-menu-print.png'); s.tap(3); time.sleep(1); s.ready()
s.option('HELP'); s.asks(); grab(720).save(D+'/shots/ref-menu-help.png'); s.tap(3); time.sleep(1); print(say()[:2])
s.tap(3); s.scroll(3); time.sleep(.3); grab().save(D+'/shots/ref-options.png'); s.tap(3); time.sleep(1); print(say()[:3])
