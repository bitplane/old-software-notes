# check.py FOLDER - compares every drawing with the record of what was typed (NAME.json)
import sys,json,math,struct,glob,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import cvdump
LT=['solid','dash','dot','dash-dot','dash-dot-dot']; PT=['plus','x','circle','box']; JV={'top':0,'bottom':8,'baseline':24}; JH={'left':0,'center':6,'right':2}
g=lambda v:f'{v:.6g}'
for j in sorted(glob.glob(sys.argv[1]+'/*.json')):
    d=json.load(open(j)); out=[]; cvdump.dump(j[:-5]+'.DWG',out.append); got=[l for l in out if re.match(r' 0x\w+ (LINE|ARC|CIRCLE|POINT|TEXT)',l)]; bad=0
    fonts={int(l.split()[2]):l for l in out if ' FONT ' in l}
    if len(got)!=len(d['rec']): print(os.path.basename(j),'has',len(got),'records, typed',len(d['rec'])); bad+=1
    for r,l in zip(d['rec'],got):
        P=lambda p:f'({g(p[0])},{g(p[1])})'
        if r[0]=='line': want=[P(r[1]),P(r[2]),f'type{LT.index(r[3])} ',f'width{g(r[4])}']
        elif r[0]=='circle': want=[P(r[1]),f'r{g(math.dist(r[1],r[2]))} ',f'type{LT.index(r[3])} ',f'width{g(r[4])}']
        elif r[0]=='arc':
            a=[math.degrees(math.atan2(q[1]-r[2][1],q[0]-r[2][0]))%360 for q in(r[1],r[3])]; want=[P(r[2]),f'r{g(math.dist(r[1],r[2]))} ',f'{g(a[0])}..{g(a[1])} ',f'type{LT.index(r[4])} ',f'width{g(r[5])}']
        elif r[0]=='point': want=[P(r[1]),f'shape{1+PT.index(r[2])} ',f'size{g(r[3])}']
        else:
            t=r[2].encode('cp1252'); want=[P(r[1]),f'height{g(r[5]/72)} ',f'angle{g(r[9])} ',f'just{JV[r[12]]|JH[r[11]]:#x} ',f'len{len(t)+1} ',repr(t+b"\0")]
            f=fonts[int(re.search(r'font(\d+)',l)[1])]; want2=[repr(r[3].encode()),f'wt{700 if "Bold" in r[4] else 400} ',f'it{int("Italic" in r[4])} ',f'ul{r[6]} ',f'so{r[7]} ']
            for w in want2:
                if w not in f: print(os.path.basename(j),'font: wanted',w,'in',f[:120]); bad+=1
        for w in want:
            if w not in l: print(os.path.basename(j),r[0],'wanted',w,'in',l); bad+=1
    print(os.path.basename(j)[:-5],len(got),'records,',bad,'differences')
