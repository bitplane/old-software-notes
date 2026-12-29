import os;exec(open(os.path.expanduser('~/work/easy-draft-data/pre.py')).read())
F=sys.argv[1]; s.start()
for n in sys.argv[2:]:
    try: s.load(n); time.sleep(1); s.move(636,476); time.sleep(.6); grab().save(f'{D}/re/{F}/{n}.png'); print('opened',n,flush=True)
    except Exception as e: print('PROBLEM',n,repr(e)); fail(); break
s.close()
