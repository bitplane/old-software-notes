import shutil
C=D+'/c/DC25/'; F={'OUTPUT.DXF':'DXF','OUT.HPG':'HPG','OUT.PS':'PS','PLOTTER.BAS':'BAS','PLOTTER.PAS':'PAS','DPLOT.OUT':'DNP','OUT.DOT':'DOT','OUT.PCL':'PCL'}
def outs(names,each=90):
  for n in names.split():
    s.main(); s.k('r',.8); s.ask('MAC\\P'+n+'.MAC'); t=time.time()
    while time.time()-t<each:
        time.sleep(1.5); q=' '.join(lines(None,0,8))
        if 'M   A   I   N' in q or 'ERROR' in q: break
    got=[]
    for f,e in F.items():
        if os.path.exists(C+f): shutil.move(C+f,D+'/out/'+n+'.'+e); got.append(e)
    print(n,round(time.time()-t),q[:90],got)
