home(); idle(make=True); upd()
first=True
for i,line in enumerate(open(D+'/names.txt')):
    a,b=line.split(); z='ZZ%02d'%i
    load(a+'.3D',empty=first); first=False
    shot('r-'+b)
    saveall(z+'.3D')
    same=os.path.exists(C+z+'.3D') and open(C+a+'.3D','rb').read()==open(C+z+'.3D','rb').read()
    print(a,b,'same' if same else 'DIFFERENT',flush=True)
print('DONE',flush=True)
