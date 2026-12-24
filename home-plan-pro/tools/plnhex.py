"""plnhex.py FILE [all] - the records of a Home Plan Pro plan: every run of bytes that isn't zero, with its place in the record"""
import re,sys,struct
b=open(sys.argv[1],'rb').read(); n=len(b)//323; print(len(b),'bytes,',n,'records, rest',len(b)%323); last={}
for k in range(n):
    r=b[k*323:k*323+323]; out=[]
    q=r[37] if k else 0; lay=r[38:38+q].decode('latin1')
    for m in re.finditer(rb'[^\0](?:\0{0,2}[^\0])*',r if k==0 else bytes(17)+r[17:37]+bytes(12)+r[49:]):
        s=m.group(); out.append(f'{m.start()}:'+(repr(s.decode('latin1')) if len(re.findall(rb'[ -~]',s))>=max(4,.75*len(s)) else s.hex(' ')))
    pts=struct.unpack_from('<4i',r,1)
    print(f'#{k} kind {r[0]} {pts} [{lay}] '+' '.join(x for x in out if int(x.split(":")[0])>=17 or 'all' in sys.argv))
