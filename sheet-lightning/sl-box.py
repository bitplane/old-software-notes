#!/usr/bin/env python3
"""sl.py WORDS - on the emulator host: keys and mouse for Sheet Lightning on :621.  t:TEXT  l:TEXT (text, Return)  k:KEY  w:SECONDS  r:DX,DY mouse counts  L left button  R right button  h:DX,DY hop to the corner, then move  s:NAME picture (640x480)"""
# Used on 1 January 2027 inside the box, display :546, work folder ~/work/sheet-lightning; DOSBox-X runs with autolock=true, mouse_emulation=locked and notes/tools/dc.conf.
import os,subprocess,sys,time
W=os.path.expanduser("~/work/sheet-lightning"); os.environ["DISPLAY"]=":546"
def x(*a): subprocess.run(["xdotool",*map(str,a)],check=False,timeout=60)
def rel(dx,dy,step=8,d=.012):
    while abs(dx)>=1 or abs(dy)>=1:
        a=max(-step,min(step,int(dx))); b=max(-step,min(step,int(dy))); x("mousemove_relative","--",a,b); dx-=a; dy-=b; time.sleep(d)
def shot(n): subprocess.run(f"import -window root -crop 1280x960+0+0 +repage png:- | convert png:- -sample 640x480! {W}/shots/{n}.png",shell=True)
def grab():
    import io,numpy as np
    from PIL import Image
    b=subprocess.run(f"import -window root -crop 1280x960+0+0 +repage ppm:-",shell=True,capture_output=True).stdout
    return np.array(Image.open(io.BytesIO(b)).convert("RGB"))[::2,::2]
ARROW=["#","##","###","####","#####","######","#######","########","#####","##.##","#...##","....##",".....##",".....##"]
def find(tries=4):
    import numpy as np
    for _ in range(tries):
        a=(grab().min(axis=2)>250); ok=np.ones((480-14,640-8),bool)
        for j,r in enumerate(ARROW):
            for i,c in enumerate(r):
                if c=="#": ok&=a[j:j+466,i:i+632]
        # the pixel right of the first one must not be white
        ok&=~a[0:466,1:633]
        q=np.argwhere(ok)
        if len(q): return int(q[0][1]),int(q[0][0])
        time.sleep(.15)
    return None
def to(X,Y,tol=3):
    for _ in range(25):
        p=find()
        if p is None: raise SystemExit("no arrow on the screen")
        dx,dy=X-p[0],Y-p[1]
        if abs(dx)<=tol and abs(dy)<=tol: return
        if p[0]>=103 and X<103: rel(-900,0,40); time.sleep(.5)      # small moves don't get it back into the left menu
        if p[0]>=103 and X<103: continue
        f=lambda d: 0 if abs(d)<=tol else (max(1,abs(int(d/2.8))) if abs(d)>8 else 1)*(1 if d>0 else -1)
        rel(f(dx),f(dy),8,.02); time.sleep(.3)
    print("arrow did not get to",X,Y,p)
PAGES=["SECTION SLIDE ANGLE PERP AXES LENG DEACT DELETE SEAM MATCH MATCH1".split(),"BEND ORTHOG CONSTRUCT OUTLINE UNHOOK LIVE OBLIQUE DRAG OFFSET COPY ROTATE".split(),"WIRE SOLID FLAT WFRAME PATTERN UNFOLD CUT LOBSTER SCALE STRAIGHT DIMENSION".split()]
TOP=dict(V3D=40,V2D=56,X=72,Y=88,Z=104,SNAP=120,ZOOM=376,HELP=392,PARAM=424)
def sig():
    "how wide the text is in each of the 11 lines, to tell the three pages apart"
    import numpy as np
    a=grab()[146:322,4:104]; m=(a.min(axis=2)>190)
    return [int(m[i*16:i*16+16].any(axis=0).nonzero()[0].max(initial=0))//8 for i in range(11)]
def page():
    w=sig()
    for i,p in enumerate(PAGES):
        if sum(abs(len(n)-1-x)<=1 for n,x in zip(p,w))>=9: return i
    return None
def cmd(name):
    "left menu command by name"
    rel(-900,0,40); time.sleep(.15)
    if name in TOP: to(75,TOP[name]); return main(["L"])
    q=[i for i,p in enumerate(PAGES) if name in p][0]
    for _ in range(4):
        n=page()
        if n==q: break
        to(75,344); main(["L"]); to(98,362); time.sleep(.2)
    else: raise SystemExit(f"page for {name} not found {sig()}")
    to(90,152+16*PAGES[q].index(name)); main(["L"])
def macro(c,v):
    a=v.split(",") if v else []
    if c=="new": main("k:Escape k:Escape k:Escape k:alt+f k:n w:.6".split())
    elif c=="save": main(["k:Escape","k:Escape","k:Escape","k:alt+f","k:v","w:.4","l:"+v,"w:.6","yes"])
    elif c=="load": main(["k:Escape","k:Escape","k:Escape","k:alt+f","k:l","w:.6","no","w:.3","l:"+v,"w:.8","no"])
    elif c=="out":   # out:N,NAME.EXT  N = line of FILES OUTPUT, 0..5
        main("k:Escape k:Escape k:Escape k:alt+u k:f w:.3".split()+["k:"+"xdhfpg"[int(a[0])],"w:.8","l:"+a[1],"w:1.5","k:Return","w:2","k:space","w:.8"])
    elif c=="cut": main(["k:Escape","k:Escape","k:Escape","k:alt+c","k:"+(v or "c"),"w:.6","k:Return","w:3"])
    elif c=="exp": main(["cut:c","out:3,"+v+"W.DXF","cut:u","out:3,"+v+"M.DXF","out:4,"+v+"F.DXF"])
    elif c=="sec":   # sec:KIND,PLACE,VALUES...  PLACE = distance along the centre line
        main(["c:SECTION","w:.4"]+["k:Down"]*"CIRC REG RECT ADAPT ADAPTEND PROPORT OVAL ROOT DIAM WIDTH HEIGHT ROOTEND".split().index(a[0])+["k:Return","w:.4"])
        if a[0]=="REG": main(["l:"+a.pop(2),"w:.4"])
        main(["r:100,-20","w:.3","k:Home","w:.3","L","w:.5","k:F5","l:"+a[1],"w:.5","L","w:.6"])
        for x in a[2:]: main(["k:F5","l:"+x,"w:.5"])
    elif c=="reg":   # reg:PLACE,SIDES,DIAMETER
        main(["c:SECTION","w:.4","k:Down","k:Return","w:.4"]+["k:Down"]*(int(a[1])-4)+["k:Return","w:.4","r:100,-20","w:.3","k:Home","w:.3","L","w:.5","k:F5","l:"+a[0],"w:.5","L","w:.6","k:F5","l:"+a[2],"w:.6"])
    elif c=="seam":   # seam:PLACE,DEGREES
        main(["c:SEAM","w:.3","r:130,-20","w:.4","L","w:.5","k:F5","l:"+a[0],"w:.5","L","w:.6","k:F5","l:"+a[1],"w:.4","L","w:.6"])
    elif c=="yes":
        g=grab()
        if tuple(g[215,185])==(203,203,203) and tuple(g[250,280])==(182,0,182): main(["a:228,250","w:.8"])
    elif c=="cross": main(["k:Escape","k:Escape","k:Escape","c:V3D","w:.3","k:Home","w:.3"])
    elif c=="no":   # answers No if a question with buttons is there
        g=grab()
        if tuple(g[215,185])==(203,203,203) and tuple(g[250,280])==(182,0,182): main(["a:303,250","w:.6"])
    elif c=="fresh": main(["new","no"])
    elif c=="at":    # at:ELEMENT,DISTANCE,DEGREES,LENGTH,DX,DY  like on, at an angle, leaning the way the mouse goes (ORTHOG off)
        main(["c:SLIDE","w:.3"]+["k:Down"]*(int(a[0])-1)+["k:Return","w:.3","r:100,-20","w:.3","k:F5","w:.2","l:"+a[1],"w:.4","L","w:.4","c:ORTHOG","c:ANGLE","w:.4","k:Return","w:.4","l:"+a[2],"w:.4","r:100,0","w:.3",f"r:{a[4]},{a[5]}","w:.4","L","w:.4","k:F5","w:.2","l:"+a[3],"w:.3","L","w:2.5","s:q","k:n","w:1","c:ORTHOG"])
    elif c=="desi": main(["a:488,376","w:.8","a:228,248","w:1.5"])   # parametric screen back to the design system
    elif c=="ana": main(["k:Escape","k:Escape","k:alt+b","w:.4","k:a","w:.8","l:"+v,"w:2","a:176,391","w:.8"])  # ana:NAME analyse a design file and show all its sizes
    elif c=="lob":   # lob:RADIUS   segmented bend from pieces 1 and 2, half angles, 5 parts, straight ends
        main("k:Escape k:Escape k:Escape k:alt+c k:g w:.5 k:l w:.8 k:Return w:.7 k:Return w:.9 k:y w:.9 k:Return w:.9 k:y w:.9".split()+["l:"+v,"w:2"])
    elif c=="room": main("k:Escape k:Escape k:Escape k:alt+s w:.4 k:r w:.6".split()+["l:"+a[0],"w:.5","l:"+a[1],"w:.5","l:"+a[2],"w:.6","k:Escape","k:Escape"])
    elif c=="opt":    # opt:MENU,LETTER  switches one line of a menu, such as opt:m,o for Copy Face
        main(["k:Escape","k:Escape","k:Escape","k:alt+"+a[0],"w:.4","k:"+a[1],"w:.4","s:opt","k:Escape","k:Escape"])
    elif c=="on":    # on:ELEMENT,DISTANCE,LENGTH[,DX,DY]  new element that starts on the centre line of another
        main(["c:SLIDE","w:.3"]+["k:Down"]*(int(a[0])-1)+["k:Return","w:.3","r:100,-20","w:.3","k:F5","w:.2","l:"+a[1],"w:.4","L","w:.4","k:Home","w:.3"]+([f"r:{a[3]},{a[4]}","w:.3"] if len(a)>4 else [])+["k:F5","w:.2","l:"+a[2],"w:.3","L","w:.8"])
    elif c in("dia","root","rad","inc"):   # default diameter, root radius, radial lines, step of all pieces
        main(["k:Escape","k:Escape","k:Escape","k:alt+c"]+dict(dia="k:g k:d",root="k:g k:r",rad="k:d k:d",inc="k:i k:Return")[c].split()+["w:.5","l:"+v,"w:.5","k:Escape","k:Escape","k:Escape"])
    elif c=="name":  # name:ELEMENT,TEXT
        main(["c:SLIDE","w:.3"]+["k:Down"]*(int(a[0])-1)+["l:"+a[1],"w:.4","k:Escape","w:.3"])
    elif c=="boot": main(["w:9","k:space","w:1.5","k:Return","w:2","L","w:.5","c:ORTHOG"])
    elif c=="el":    # el:X,Y,Z,LENGTH[,DX,DY]   first end, length; goes along the axis nearest to the origin, or to the mouse moved DX,DY from there (ORTHOG on)
        main(["cross","k:F5","w:.2","l:"+",".join(a[:3]),"w:.5","k:Home","w:.3"]+([f"r:{a[4]},{a[5]}","w:.3"] if len(a)>4 else [])+["k:F5","w:.2","l:"+a[3],"w:.3","L","w:.8"])
    else: return False
    return True
def main(ws):
    for w in ws:
        c,_,v=w.partition(":")
        if c=="w": time.sleep(float(v))
        elif c=="t": x("type","--delay","70","--",v)
        elif c=="l": x("type","--delay","70","--",v); time.sleep(.15); x("key","Return"); time.sleep(.5)
        elif c=="k":
            for k in v.split(): x("key","--delay","70",k); time.sleep(.2)
        elif c=="r": rel(*map(float,v.split(","))); time.sleep(.15)
        elif c in("L","R"): b=1 if c=="L" else 3; x("mousedown",b); time.sleep(.1); x("mouseup",b); time.sleep(.35)
        elif c=="s": shot(v)
        elif c=="alt":
            x("keydown","Alt_L"); time.sleep(.1)
            for d in v: x("key","KP_"+d); time.sleep(.1)
            x("keyup","Alt_L"); time.sleep(.3)
        elif c in("a","m"): to(*map(int,v.split(","))); main(["L"]) if c=="a" else None
        elif c=="d": rel(-900,0,40); time.sleep(.2); to(40,int(v)); main(["L"])   # design menu line at height v
        elif c=="c": cmd(v)
        elif c=="P": print(page(),sig())
        elif c=="f": print(find())
        elif not macro(c,v): raise SystemExit("what is "+w)
if __name__=="__main__": main(sys.argv[1:])
