# folders.py ARCADE.PFD: own drawings go in C:\PLAN, symbols come from the folder the disk brings; name fields empty
import sys
p=sys.argv[1]; d=bytearray(open(p,"rb").read())
for o in range(0,len(d)-79,80):
    r=bytes(d[o:o+80]); path=r[:60].split(b"\0")[0]; name=r[60:].split(b"\0")[0]; print(o,path,name,end=" -> ")
    if name.endswith(b".SMD"): new,n=b"C:\\ARCADE\\SYMBOLE.DAT\\",b"HAUS.SMD" if name==b"HAUS.SMD" else name
    elif name.endswith((b".BID",b".ZNG")): new,n=b"C:\\PLAN\\",b""
    else: print("same"); continue
    d[o:o+80]=new.ljust(60,b"\0")+n.ljust(20,b"\0"); print(new,n)
open(p,"wb").write(d)
