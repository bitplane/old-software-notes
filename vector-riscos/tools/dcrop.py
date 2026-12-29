import sys,subprocess
# dcrop.py BASE OUT.png SHOT... : crop each shot to what differs from BASE (or from the shot before, with BASE=-) and put all on one sheet
base,out,*shots=sys.argv[1:]
def raw(f): return subprocess.run(['convert',f,'-depth','8','rgb:-'],capture_output=True).stdout
W,H=1024,800; prev=raw(base) if base!='-' else None; tiles=[]
for s in shots:
    r=raw(s); b=prev
    rows=[y for y in range(20,H) if r[y*W*3:(y+1)*W*3]!=b[y*W*3:(y+1)*W*3]]
    if rows:
        x0,x1=W,0
        for y in rows:
            a=r[y*W*3:(y+1)*W*3]; c=b[y*W*3:(y+1)*W*3]
            d=[x for x in range(0,W) if a[x*3:x*3+3]!=c[x*3:x*3+3]]
            x0=min(x0,d[0]); x1=max(x1,d[-1])
        t=s.replace('.png','_c.png'); subprocess.run(['convert',s,'-crop','%dx%d+%d+%d'%(x1-x0+9,rows[-1]-rows[0]+9,max(x0-4,0),max(rows[0]-4,0)),'+repage',t]); tiles.append(t)
    else: tiles.append(s.replace('.png','_c.png')); subprocess.run(['convert','-size','200x40','xc:white','-annotate','+5+25','NO CHANGE',tiles[-1]])
    if base=='-': prev=r
subprocess.run(['montage','-label','%t','-geometry','+4+4','-tile','4x','-background','#888']+tiles+[out])
