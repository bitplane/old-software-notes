from hand import *
h=Hand(); print(h.frame()); a=h.avi; f=open(a.path,'rb'); print(a.pos, os.path.getsize(a.path)); f.seek(a.pos-40); print(f.read(200))
