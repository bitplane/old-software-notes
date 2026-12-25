"""paths.py - on brett: reads the top of the program's screen in everything the film shows, four times a second, and prints all lines that look like a path or a file"""
import sys,os,subprocess,re; R=os.path.expanduser('~/tmp/jw-cad-film/'); sys.path[:0]=[R+'film',R]
import stills; from jwlib import words; from PIL import Image
tl,v,T=stills.whole_film(); seen={}; n=0; want={}
for k,a,b,s,e in tl:
    if k[0]=='*': continue
    t=s
    while t<=e: want.setdefault(k,set()).add(round((a+(b-a)*((t-s)/(e-s) if e>s else 0))*30)); t+=.25
    want[k].add(round(b*30)-1 if b>a else round(b*30))
for k,F in want.items():
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-i',f'{R}rec/{k}.mkv','-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); i=0; last=None
    while len(b:=p.stdout.read(921600))==921600:
        if i in F:
            c=Image.frombytes('RGB',(640,480),b).crop((0,0,640,112)); n+=1
            if c.tobytes()!=last:
                last=c.tobytes(); q=''.join(w[0] for w in words(c,(0,0,640,112)))
                if re.search(r'path|JWC|\.jw|\.dxf|bytes|\\|¥|DOC|C:',q,re.I): seen.setdefault(re.sub(r'\d','#',q)[:90],[]).append((k,round(i/30,1)))
        i+=1
print(n,'frames read'); [print(len(x),x[0],x[-1],q) for q,x in seen.items()]
