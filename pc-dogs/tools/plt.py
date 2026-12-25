import struct,sys
for f in sys.argv[1:]:
    b=open(f,'rb').read(); w=struct.unpack('<%di'%(len(b)//4),b); out=[]; i=0
    while i<len(w):
        assert w[i]==248 and w[i+61]==248,(i,w[i],w[i+61]); out+=w[i+1:i+61]; i+=62
    print(f,len(w)//62,'records; head',out[:7]); i=24+0
    print(out[7:200] if 'X' in f else ''); 
    # find the start of the drawing: the text 1/1
    s=[k for k in range(len(out)) if out[k:k+1]==[int.from_bytes(b'1/1 ','little')]][0]+1; print(out[s:s+170])
