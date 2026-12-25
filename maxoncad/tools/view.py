for f in os.environ.get('F','').split(','):
    h.load(f,path='test',wait=3); p=h.find('Nein',exact=True) and h.find('Ja',exact=True); p and (shot('font'),h.click(*p),time.sleep(3)); h.goto(300,300); h.type('v'); time.sleep(.8); h.goto(530,60); shot('v_'+f); print(f,h.status(),h.shut())
