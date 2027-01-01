# draw.py is run by run.py with BATCH and ONLY from the environment: draws, saves, takes a picture
exec(open(W+'/lib.py').read()); exec(open(W+'/'+os.environ['BATCH']+'.py').read())
only=os.environ.get('ONLY','').split()
pass
for dos,name,f,after in D:
    if only and dos not in only: continue
    t0=time.time()
    try:
        s.home(); s.new(); f(s); save(s,dos); pic(s,'s_'+dos)
        if after: after(s)
        print(dos,name,'ok',round(time.time()-t0),flush=True)
    except Problem as e:
        print(dos,name,'PROBLEM',str(e)[:200],flush=True); shot('problem_'+dos)
        try: s.home()
        except Problem: s.press(3); time.sleep(.5); s.key('o'); time.sleep(.5); s.home()
