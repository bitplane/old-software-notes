"""timeline.py [REC] - which moment of the recording is on the screen when, how close, and where each sentence starts. Writes work/timeline.json"""
import glob,json,sys,wave
R=sys.argv[1] if len(sys.argv)>1 else 't1'; GAP,LINE=.3,.6; B=json.load(open('work/takes.json'))
def secs(f):
    with wave.open(f) as w: return w.getnframes()/w.getframerate()
V={i:[(f,secs(f)) for f in sorted(glob.glob(f'takes/{k}.*.wav'))] for i,k in B.items()}
# parts of the screen: left, top, width (height is two thirds) or left, top, width, height
ALL=(0,0,1440); ROOM=(340,118,740); BAS=(365,118,520); DOWN=(500,360,620); HALL=(560,440,600); BIG=(0,104,1284); LIST=(0,60,800); L2=(0,107,1000); BAR=(0,400,840); PLAN=(335,107,870); PW=(200,70,900); OUT=(335,107,1174); P2=(335,107,1000); TOI=(370,370,440); DOORV=(560,380,420)
DLG=(395,282,636); FLD=(560,330,330); GREEN=(370,230,330); SM=(0,110,480); CAM=(0,500,300); V3=(312,107,1126,751); MIR=(880,400,520); BATH=(425,185,700); DIM=(325,107,1113); ML=(405,275,630); MLC=(410,290,420); NUM=(0,890,300,70); POST=(4,552,306,330)
exec(open('film/scenes.txt').read())
voice=[]; items=[]; where={}; t=.7; ends={}
for q in open('plan/script.txt'):
    if q[0]=='#': continue
    l=q.split('|')[1]; where[l]=t; S=[]
    for k,(f,n) in enumerate(V[l]): S.append(t); voice.append((f,t)); t+=n+GAPS.get(l,GAP)+EX.get(f'{l}.{k}',0)
    for k,o,a,b,v in A[l]: items.append([l,max(0,S[k]+o) if items else 0,a,b,v])
    t+=LINE-GAPS.get(l,GAP); ends[l]=t
run=t; pic=[]
for i,(l,s,a,b,v) in enumerate(items):
    z=items[i+1][1] if i+1<len(items) else run
    assert z>s,(l,s,z)
    k=R
    if isinstance(a,str): pic.append((a,0,z-s,s,z,v)); continue
    r=max(1,(b-a)/(z-s)) if b>a else 1; e=min(z,s+(b-a)/r) if b>a else s
    if e>s: pic.append((R,a,a+(e-s)*r,s,e,v))
    if z-e>.001: pic.append((R,a+(e-s)*r,a+(e-s)*r,e,z,v))
    if r>1.7: print('fast',l,round(a,1),round(r,2))
    if z-e>5: print('still',l,round(z-e,1))
pic.append(('*card',0,4,run,run+4,BIG)); T=run+4
print('length %d:%04.1f'%divmod(T,60),{k:round(v,1) for k,v in where.items()})
json.dump(dict(length=T,pic=pic,voice=voice,where=where),open('work/timeline.json','w'))
