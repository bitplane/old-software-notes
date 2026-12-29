"""all.py make|open NAME... - one fresh start of Hatari for each drawing"""
import os,subprocess,sys,shutil
D=os.path.expanduser('~/work/st-cad-kidron-data'); os.chdir(D+'/k')
exec(open('draw.py').read())
mode=sys.argv[1]; C=D+'/drive/STCAD/'
names=sys.argv[2:] or list(T)
for i,n in enumerate(names):
    scr,rom,code=T[n]
    env=dict(os.environ,ROM=rom,SCR=scr)
    subprocess.run(['bash','fresh.sh',scr],env=env)
    if mode=='make':
        body="begin()\n"+code+f"\naway(); shot('{n}'); save('{n}')\n"
    else:
        r='R%02d'%list(T).index(n)
        if os.path.exists(C+r+'.CAD'): os.remove(C+r+'.CAD')
        body=f"begin(); away(); load('{n}'); away(); time.sleep(.7); shot('{n}-opened'); cmd('save',.6); cmd('{r}',1.5)\n"
    open(n+'.step.py','w').write(body)
    p=subprocess.run(['timeout','90','bash','run.sh',n+'.step.py'],env=env,capture_output=True,text=True)
    if p.returncode: print(n,'SCRIPT FAILED',p.stderr[-300:])
    f=C+n+'.CAD'
    if mode=='make':
        print(n,open(f,'rb').read().decode('latin-1').replace('\r\n','|') if os.path.exists(f) else 'NOT SAVED',flush=True)
    else:
        r=C+'R%02d.CAD'%list(T).index(n)
        if not os.path.exists(r): print(n,'NOT SAVED AGAIN',flush=True); continue
        a=open(f,'rb').read(); b=open(r,'rb').read()
        print(n,'same + one empty record' if b==a+b'\0\r\n0\r\n0\r\n\r\n0\r\n0\r\n' else 'DIFFERENT '+b.decode('latin-1').replace('\r\n','|'),flush=True)
print('ALLDONE',flush=True)
