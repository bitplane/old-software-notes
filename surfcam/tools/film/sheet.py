"""sheet.py FILM - on brett: for every spoken piece the picture at its middle and its end, with the words, in work/w1.png and on"""
import json,os,re,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
R=os.path.expanduser('~/tmp/surfcam-film/'); V=json.load(open(R+'plan/timeline.json'))['voice']; S=json.load(open(R+'voice/sent.json')); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
T={}
for l in open(R+'plan/script.txt'):
    if l[0]!='#': _,i,t,_=l.split('|'); T[i]=re.split(r'(?<=[.?!]) ',t)
C=[]
for l,a,b,t in V:
    e=S[l]; assert len(T[l])==len(e)-1,(l,T[l],e); w=' '.join(T[l][k] for k in range(len(T[l])) if a-.01<=e[k]<b-.01)
    C+=[(t+(b-a)*.5,l,w),(t+b-a,l,'(end) ')]
W,H=478,398; N=20
for p in range(0,len(C),N):
    im=Image.new('RGB',(W*4,H*5),'white'); d=ImageDraw.Draw(im)
    for k,(t,l,w) in enumerate(C[p:p+N]):
        b=subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t:.2f}','-i',sys.argv[1],'-frames:v','1','-vf','crop=1440:1080:240:0,scale=472:354','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        x,y=k%4*W,k//4*H; im.paste(Image.frombytes('RGB',(472,354),b),(x,y)); q=f'{l} {int(t//60)}:{t%60:04.1f} {w}'; d.text((x+2,y+356),q[:66]+'\n'+q[66:132]+'\n'+q[132:198],font=ImageFont.truetype(F.path,12),fill='black',spacing=1)
    im.save(f'{R}work/w{p//N+1}.png')
