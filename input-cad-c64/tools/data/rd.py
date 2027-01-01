import sys,importlib.util,os
s=importlib.util.spec_from_file_location('r',os.environ.get('WORKSHOP','.')+'/programs/input-cad-c64/new/notes/tools/inputcad.py'); R=importlib.util.module_from_spec(s); s.loader.exec_module(R)
for f in sys.argv[1:]:
    d=open('out/%s.g'%f,'rb').read(); r=R.read(d)
    C=[tuple(c.values()) for c in r['circles']]
    print(f,len(d),'L%d C%d T%d O%d P%d'%(len(r['lines']),len(C),len(r['texts']),len(r['objects']),len(r['placed'])))
