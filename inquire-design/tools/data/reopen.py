import sys; sys.path.insert(0,'s'); from lib import *
resume()
for n in sys.argv[1:]:
    try:
        ensure(); clear()
        t=opn(n)
        if t!='C:\\d\\%s.ipf - Inquire Design'%n:
            shot('fail_open_'+n); print(n,'NOT OPEN title=',repr(t),[sh('xdotool','getwindowname',x) for x in sh('xdotool','search','--onlyvisible','--name','.').split()],flush=True); k('Return','Escape','Escape',t=1); continue
        if n!='view-front-wireframe': k('ctrl+u',t=.6); view('i')
        else: w(1.5)
        reminder() and view('i')
        t2=title(); shot('../pictures/'+n,crop='748x517+147+60')
        print(n,'OK' if t2==t else 'TITLE CHANGED '+t2,flush=True)
        if n.startswith(('group-','two-model')) or n in('name-accents','name-long','name-empty','duplicate-deleted'):
            c(52,66,1.5); c(71,82,1.5); shot('tree_'+n,crop='141x200+0+22')
    except Exception as e: print(n,'FAIL',e,flush=True)
pause()
