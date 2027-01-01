# batch.py LIST NAME...: runs the named recipes of LIST, prints what the reader finds
exec(open(D+'/scripts/draw.py').read()); exec(open(D+'/scripts/'+sys.argv[2]).read())
sys.path.insert(0,D); import gvf
for n in sys.argv[3:]:
    t=time.time(); D_[n](); s.still()
    b=open(f'{D}/cc/PC3D/{n}.GVF','rb').read()
    out=[(k,F.get('layer'),F.get('fg'),F.get('col'),F.get('style'),F.get('bg'),F.get('pat'),F.get('centre'),[len(r[2]) for r in R],[r[2][:4] for r in R][:1]) for k,F,R in gvf.read(b) if k!='end']
    print(n,len(b),round(time.time()-t),'s',len(out),out[:3],flush=True)
